import os
import zipfile
import xml.etree.ElementTree as ET


class PartInstance:
    def __init__(self, model_index, title, part_def, x, y, z=2.5):
        self.model_index = model_index
        self.title = title
        self.part_def = part_def
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)
        # {conn_id: [(wire_conn_id, wire_model_index, "breadboardWire"), ...]}
        self.connects = {}

    def pin_scene_pos(self, pin_query):
        cid = self.part_def.find_connector(pin_query)
        px, py = self.part_def.pin_coords[cid]
        return cid, self.x + px, self.y + py

    def add_connect(self, cid, wire_conn_id, wire_model_index):
        self.connects.setdefault(cid, []).append((wire_conn_id, wire_model_index, "breadboardWire"))


class WireInstance:
    def __init__(self, model_index, title, x0, y0, x1, y1, color, src_inst, src_cid, dst_inst, dst_cid, z=3.5):
        self.model_index = model_index
        self.title = title
        self.x0 = float(x0)
        self.y0 = float(y0)
        self.x1 = float(x1)
        self.y1 = float(y1)
        self.color = color
        self.src_inst = src_inst
        self.src_cid = src_cid
        self.dst_inst = dst_inst
        self.dst_cid = dst_cid
        self.z = float(z)


class FritzingProject:
    def __init__(self, project_name):
        self.project_name = project_name
        self._next_id = 1000
        self.parts = []
        self.wires = []
        self.ino_files = []  # [(arc_name, bytes)]

    def _alloc_id(self):
        val = self._next_id
        self._next_id += 1
        return val

    def add_ino(self, filepath, arc_name=None):
        with open(filepath, "rb") as f:
            data = f.read()
        self.ino_files.append((arc_name or os.path.basename(filepath), data))

    def add_part(self, title, part_def, x, y, z=2.5):
        inst = PartInstance(self._alloc_id(), title, part_def, x, y, z=z)
        self.parts.append(inst)
        return inst

    def connect(self, src_inst, src_pin, dst_inst, dst_pin, color="#22aa44"):
        src_cid, x0, y0 = src_inst.pin_scene_pos(src_pin)
        dst_cid, x1, y1 = dst_inst.pin_scene_pos(dst_pin)
        w_id = self._alloc_id()
        w_title = f"Wire{len(self.wires) + 1}"
        w = WireInstance(
            w_id, w_title, x0, y0, x1, y1, color,
            src_inst, src_cid, dst_inst, dst_cid,
            z=3.5 + len(self.wires) * 0.0001
        )
        self.wires.append(w)
        src_inst.add_connect(src_cid, "connector0", w_id)
        dst_inst.add_connect(dst_cid, "connector1", w_id)
        return w

    def build_fz_xml(self):
        root = ET.Element("module", {
            "fritzingVersion": "0.9.4b.01.00",
            "icon": ".png",
        })
        views_el = ET.SubElement(root, "views")
        ET.SubElement(views_el, "view", {
            "name": "breadboardView",
            "backgroundColor": "#ffffff",
            "gridSize": "0.1in",
            "showGrid": "1",
            "alignToGrid": "1",
            "viewFromBelow": "0",
        })
        ET.SubElement(views_el, "view", {
            "name": "schematicView",
            "backgroundColor": "#ffffff",
            "gridSize": "0.1in",
            "showGrid": "1",
            "alignToGrid": "1",
            "viewFromBelow": "0",
        })
        ET.SubElement(views_el, "view", {
            "name": "pcbView",
            "backgroundColor": "#333333",
            "gridSize": "0.05in",
            "showGrid": "1",
            "alignToGrid": "1",
            "viewFromBelow": "0",
        })

        instances_el = ET.SubElement(root, "instances")

        for inst in self.parts:
            iel = ET.SubElement(instances_el, "instance", {
                "moduleIdRef": inst.part_def.module_id,
                "modelIndex": str(inst.model_index),
                "path": inst.part_def.fzp_path_in_fz,
            })
            ET.SubElement(iel, "title").text = inst.title
            v_el = ET.SubElement(iel, "views")
            bb_el = ET.SubElement(v_el, "breadboardView", {"layer": "breadboard"})
            ET.SubElement(bb_el, "geometry", {
                "z": f"{inst.z:.4f}",
                "x": f"{inst.x:.4f}",
                "y": f"{inst.y:.4f}",
            })
            if inst.connects:
                conns_el = ET.SubElement(bb_el, "connectors")
                for cid, clist in inst.connects.items():
                    layer = inst.part_def.connectors[cid]["layer"]
                    cel = ET.SubElement(conns_el, "connector", {
                        "connectorId": cid,
                        "layer": layer,
                    })
                    ET.SubElement(cel, "geometry", {"x": "0", "y": "0"})
                    cs_el = ET.SubElement(cel, "connects")
                    for w_cid, w_mid, w_layer in clist:
                        ET.SubElement(cs_el, "connect", {
                            "connectorId": w_cid,
                            "modelIndex": str(w_mid),
                            "layer": w_layer,
                        })

        for w in self.wires:
            wel = ET.SubElement(instances_el, "instance", {
                "moduleIdRef": "WireModuleID",
                "modelIndex": str(w.model_index),
                "path": ":/resources/parts/core/wire.fzp",
            })
            ET.SubElement(wel, "title").text = w.title
            v_el = ET.SubElement(wel, "views")
            bb_el = ET.SubElement(v_el, "breadboardView", {"layer": "breadboardWire"})
            dx = w.x1 - w.x0
            dy = w.y1 - w.y0
            ET.SubElement(bb_el, "geometry", {
                "z": f"{w.z:.5f}",
                "x": f"{w.x0:.4f}",
                "y": f"{w.y0:.4f}",
                "x1": "0",
                "y1": "0",
                "x2": f"{dx:.4f}",
                "y2": f"{dy:.4f}",
                "wireFlags": "64",
            })
            ET.SubElement(bb_el, "wireExtras", {
                "mils": "22.2222",
                "color": w.color,
                "opacity": "1",
                "banded": "0",
            })
            conns_el = ET.SubElement(bb_el, "connectors")

            # connector0 -> src
            c0 = ET.SubElement(conns_el, "connector", {"connectorId": "connector0", "layer": "breadboardWire"})
            ET.SubElement(c0, "geometry", {"x": "0", "y": "0"})
            cs0 = ET.SubElement(c0, "connects")
            ET.SubElement(cs0, "connect", {
                "connectorId": w.src_cid,
                "modelIndex": str(w.src_inst.model_index),
                "layer": w.src_inst.part_def.connectors[w.src_cid]["layer"],
            })

            # connector1 -> dst
            c1 = ET.SubElement(conns_el, "connector", {"connectorId": "connector1", "layer": "breadboardWire"})
            ET.SubElement(c1, "geometry", {"x": "0", "y": "0"})
            cs1 = ET.SubElement(c1, "connects")
            ET.SubElement(cs1, "connect", {
                "connectorId": w.dst_cid,
                "modelIndex": str(w.dst_inst.model_index),
                "layer": w.dst_inst.part_def.connectors[w.dst_cid]["layer"],
            })

        ET.indent(root, space="    ")
        return b'<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding="utf-8")

    def save_fzz(self, out_fzz_path):
        os.makedirs(os.path.dirname(out_fzz_path), exist_ok=True)
        fz_name = os.path.splitext(os.path.basename(out_fzz_path))[0] + ".fz"
        fz_bytes = self.build_fz_xml()
        written = set()
        with zipfile.ZipFile(out_fzz_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
            z.writestr(fz_name, fz_bytes)
            written.add(fz_name)
            for arc_name, data in self.ino_files:
                if arc_name not in written:
                    z.writestr(arc_name, data)
                    written.add(arc_name)
            for inst in self.parts:
                for arc_name, data in inst.part_def.bundle_files.items():
                    if arc_name not in written:
                        z.writestr(arc_name, data)
                        written.add(arc_name)
        return out_fzz_path
