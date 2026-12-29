import os
import re
import math
import zipfile
import xml.etree.ElementTree as ET

FZ_ROOT = r"C:\Users\Admin\Downloads\fritzing-software\fritzing-software\fritzing-software\forzip\fritzing-3d61c58421bdb63ca903bb5d11310a257f1ec0ed-develop-548.64.pc"
PARTS_DIR = os.path.join(FZ_ROOT, "fritzing-parts")
CUSTOM_PARTS_DIR = r"C:\Users\Admin\Downloads\Antigravity_Fritzing_AutoBuild_Starter\output\custom_parts"
os.makedirs(CUSTOM_PARTS_DIR, exist_ok=True)


def _parse_length_to_90dpi(val_str):
    """Convert SVG length string (in, mm, cm, pt, px, or unitless) to 90-DPI Fritzing units."""
    if not val_str:
        return None
    s = val_str.strip()
    m = re.match(r"^([+-]?[0-9]*\.?[0-9]+(?:[eE][+-]?[0-9]+)?)\s*([a-zA-Z%]*)$", s)
    if not m:
        return None
    num = float(m.group(1))
    unit = m.group(2).lower()
    if unit == "in":
        return num * 90.0
    elif unit == "mm":
        return num * (90.0 / 25.4)
    elif unit == "cm":
        return num * (90.0 / 2.54)
    elif unit == "pt":
        return num * (90.0 / 72.0)
    elif unit in ("px", ""):
        return num
    return num


def _parse_transform(t_str):
    """Parse SVG transform attribute into a 2D affine matrix (a, b, c, d, e, f)."""
    mat = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    if not t_str:
        return mat
    for m in re.finditer(r"(\w+)\s*\(([^)]+)\)", t_str):
        fn = m.group(1).lower()
        args = [float(x) for x in re.split(r"[\s,]+", m.group(2).strip()) if x]
        if fn == "translate":
            tx = args[0]
            ty = args[1] if len(args) > 1 else 0.0
            cur = (1.0, 0.0, 0.0, 1.0, tx, ty)
        elif fn == "scale":
            sx = args[0]
            sy = args[1] if len(args) > 1 else sx
            cur = (sx, 0.0, 0.0, sy, 0.0, 0.0)
        elif fn == "rotate":
            ang = math.radians(args[0])
            ca, sa = math.cos(ang), math.sin(ang)
            if len(args) == 3:
                cx, cy = args[1], args[2]
                cur = (ca, sa, -sa, ca, cx - ca * cx + sa * cy, cy - sa * cx - ca * cy)
            else:
                cur = (ca, sa, -sa, ca, 0.0, 0.0)
        elif fn == "matrix" and len(args) == 6:
            cur = tuple(args)
        else:
            cur = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
        # multiply mat * cur
        a1, b1, c1, d1, e1, f1 = mat
        a2, b2, c2, d2, e2, f2 = cur
        mat = (
            a1 * a2 + c1 * b2,
            b1 * a2 + d1 * b2,
            a1 * c2 + c1 * d2,
            b1 * c2 + d1 * d2,
            a1 * e2 + c1 * f2 + e1,
            b1 * e2 + d1 * f2 + f1,
        )
    return mat


def _apply_mat(mat, x, y):
    a, b, c, d, e, f = mat
    return (a * x + c * y + e, b * x + d * y + f)


def _elem_center_in_svg(elem):
    tag = elem.tag.split("}")[-1].lower()
    if tag in ("circle", "ellipse"):
        cx = float(elem.attrib.get("cx", 0))
        cy = float(elem.attrib.get("cy", 0))
        return (cx, cy)
    elif tag == "rect":
        x = float(elem.attrib.get("x", 0))
        y = float(elem.attrib.get("y", 0))
        w = float(elem.attrib.get("width", 0))
        h = float(elem.attrib.get("height", 0))
        return (x + w / 2.0, y + h / 2.0)
    elif tag == "line":
        x1 = float(elem.attrib.get("x1", 0))
        y1 = float(elem.attrib.get("y1", 0))
        x2 = float(elem.attrib.get("x2", 0))
        y2 = float(elem.attrib.get("y2", 0))
        return ((x1 + x2) / 2.0, (y1 + y2) / 2.0)
    elif tag == "path":
        d = elem.attrib.get("d", "")
        nums = [float(n) for n in re.findall(r"[+-]?[0-9]*\.?[0-9]+", d)]
        if len(nums) >= 2:
            # Approximate bounding box center for simple paths
            xs = nums[0::2]
            ys = nums[1::2]
            return ((min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0)
    elif tag == "polygon":
        pts = [float(n) for n in re.findall(r"[+-]?[0-9]*\.?[0-9]+", elem.attrib.get("points", ""))]
        if len(pts) >= 2:
            xs = pts[0::2]
            ys = pts[1::2]
            return ((min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0)
    # Fallback: check children
    for ch in elem:
        c = _elem_center_in_svg(ch)
        if c is not None:
            return c
    return (0.0, 0.0)


def extract_svg_pin_positions(svg_bytes):
    """Return (width_90dpi, height_90dpi, {svg_id: (x_90dpi, y_90dpi)})."""
    root = ET.fromstring(svg_bytes)
    w_90 = _parse_length_to_90dpi(root.attrib.get("width"))
    h_90 = _parse_length_to_90dpi(root.attrib.get("height"))
    vb = root.attrib.get("viewBox")
    if vb:
        parts = [float(x) for x in re.split(r"[\s,]+", vb.strip()) if x]
        vx, vy, vw, vh = parts[0], parts[1], parts[2], parts[3]
    else:
        vx, vy, vw, vh = 0.0, 0.0, w_90 or 100.0, h_90 or 100.0
    if w_90 is None:
        w_90 = vw
    if h_90 is None:
        h_90 = vh
    sx = w_90 / vw if vw else 1.0
    sy = h_90 / vh if vh else 1.0

    pins = {}

    def walk(node, mat):
        cur_t = _parse_transform(node.attrib.get("transform"))
        # combine mat * cur_t
        a1, b1, c1, d1, e1, f1 = mat
        a2, b2, c2, d2, e2, f2 = cur_t
        nmat = (
            a1 * a2 + c1 * b2,
            b1 * a2 + d1 * b2,
            a1 * c2 + c1 * d2,
            b1 * c2 + d1 * d2,
            a1 * e2 + c1 * f2 + e1,
            b1 * e2 + d1 * f2 + f1,
        )
        nid = node.attrib.get("id", "")
        if nid and ("connector" in nid or "pin" in nid):
            c = _elem_center_in_svg(node)
            if c is not None:
                ux, uy = _apply_mat(nmat, c[0], c[1])
                pins[nid] = ((ux - vx) * sx, (uy - vy) * sy)
        for ch in node:
            walk(ch, nmat)

    walk(root, (1.0, 0.0, 0.0, 1.0, 0.0, 0.0))
    return w_90, h_90, pins


class PartDef:
    def __init__(self, module_id, fzp_path_in_fz, title, connectors, pin_coords, width, height, bundle_files=None):
        self.module_id = module_id
        self.fzp_path_in_fz = fzp_path_in_fz
        self.title = title
        self.connectors = connectors  # {conn_id: {"name": name, "layer": layer, "svgId": svgId}}
        self.pin_coords = pin_coords  # {conn_id: (x_90dpi, y_90dpi)}
        self.width = width
        self.height = height
        self.bundle_files = bundle_files or {}  # {archive_name: bytes}

    def find_connector(self, pin_query):
        """Find connectorId by exact id, exact name, token match, or substring."""
        if pin_query in self.connectors:
            return pin_query
        q = pin_query.lower()
        for cid, info in self.connectors.items():
            if info["name"].lower() == q:
                return cid
        for cid, info in self.connectors.items():
            tokens = re.split(r"[\s/]+", info["name"].lower())
            if q in tokens:
                return cid
        for cid, info in self.connectors.items():
            if q in info["name"].lower():
                return cid
        raise KeyError(f"Pin '{pin_query}' not found in part '{self.title}' ({list(v['name'] for v in self.connectors.values())})")


def load_core_part(fzp_rel_path):
    """Load a built-in Fritzing part from fritzing-parts/core/."""
    fzp_full = os.path.join(PARTS_DIR, fzp_rel_path)
    root = ET.parse(fzp_full).getroot()
    mid = root.attrib["moduleId"]
    t_el = root.find("title")
    title = t_el.text if t_el is not None else mid
    bb_layers = root.find("./views/breadboardView/layers")
    bb_img_rel = bb_layers.attrib["image"]
    bb_svg_full = None
    for sub in ("core", "contrib", "obsolete", "user"):
        cand = os.path.join(PARTS_DIR, "svg", sub, bb_img_rel)
        if os.path.exists(cand):
            bb_svg_full = cand
            break
    if bb_svg_full is None:
        raise FileNotFoundError(f"SVG not found for {fzp_rel_path}: {bb_img_rel}")
    with open(bb_svg_full, "rb") as f:
        w, h, svg_pins = extract_svg_pin_positions(f.read())

    connectors = {}
    pin_coords = {}
    for c in root.findall("./connectors/connector"):
        cid = c.attrib["id"]
        cname = c.attrib.get("name", cid)
        p = c.find("./views/breadboardView/p")
        if p is None:
            continue
        layer = p.attrib.get("layer", "breadboard")
        svg_id = p.attrib.get("svgId", cid + "pin")
        if layer == "unknown":
            continue
        connectors[cid] = {"name": cname, "layer": layer, "svgId": svg_id}
        pin_coords[cid] = svg_pins.get(svg_id, (w / 2.0, h / 2.0))

    # Fritzing references core parts via relative path or absolute path; core moduleIdRef resolves via parts.db
    return PartDef(mid, fzp_full.replace("\\", "/"), title, connectors, pin_coords, w, h, bundle_files={})


def load_fzpz_part(fzpz_filename):
    """Load a .fzpz archive from FZ_ROOT and prepare it for bundling inside .fzz."""
    fzpz_path = os.path.join(FZ_ROOT, fzpz_filename)
    bundle = {}
    fzp_bytes = None
    fzp_name = None
    with zipfile.ZipFile(fzpz_path, "r") as z:
        for name in z.namelist():
            data = z.read(name)
            bundle[name] = data
            if name.endswith(".fzp"):
                fzp_bytes = data
                fzp_name = name

    root = ET.fromstring(fzp_bytes)
    mid = root.attrib["moduleId"]
    t_el = root.find("title")
    title = t_el.text if t_el is not None else mid
    bb_layers = root.find("./views/breadboardView/layers")
    bb_img_rel = bb_layers.attrib["image"]
    # In fzpz, svg files are named svg.breadboard.<basename>
    bb_svg_name = "svg.breadboard." + os.path.basename(bb_img_rel)
    if bb_svg_name not in bundle:
        # fallback search
        for k in bundle:
            if k.startswith("svg.breadboard."):
                bb_svg_name = k
                break
    w, h, svg_pins = extract_svg_pin_positions(bundle[bb_svg_name])

    connectors = {}
    pin_coords = {}
    for c in root.findall("./connectors/connector"):
        cid = c.attrib["id"]
        cname = c.attrib.get("name", cid)
        p = c.find("./views/breadboardView/p")
        if p is None:
            continue
        layer = p.attrib.get("layer", "breadboard")
        svg_id = p.attrib.get("svgId", cid + "pin")
        connectors[cid] = {"name": cname, "layer": layer, "svgId": svg_id}
        pin_coords[cid] = svg_pins.get(svg_id, (w / 2.0, h / 2.0))

    return PartDef(mid, fzp_name, title, connectors, pin_coords, w, h, bundle_files=bundle)


def create_custom_module_part(
    part_id,
    title,
    label,
    left_pins=None,
    right_pins=None,
    top_pins=None,
    bottom_pins=None,
    body_color="#1f3a52",
    accent_color="#2d5980",
    width_in=None,
    height_in=None,
    notes="",
):
    """
    Create a clean, valid custom Fritzing part (.fzp + breadboard/schematic/pcb/icon SVGs),
    save to output/custom_parts/<part_id>/, and return a PartDef ready for bundling in .fzz.
    Note: Footprints are custom breadboard/schematic/PCB representations (0.1 in pin pitch).
    """
    left_pins = left_pins or []
    right_pins = right_pins or []
    top_pins = top_pins or []
    bottom_pins = bottom_pins or []

    pitch = 9.0  # 0.1 inch in 90-DPI Fritzing units
    max_lr = max(len(left_pins), len(right_pins), 2)
    max_tb = max(len(top_pins), len(bottom_pins), 2)

    w = (width_in * 90.0) if width_in else max(108.0, (max_tb + 3) * pitch)
    h = (height_in * 90.0) if height_in else max(72.0, (max_lr + 3) * pitch)

    # Build pin positions in 90-DPI SVG coordinates
    all_pins = []  # (cid, name, x, y, align)
    idx = 0
    if left_pins:
        y0 = (h - (len(left_pins) - 1) * pitch) / 2.0
        for i, pname in enumerate(left_pins):
            all_pins.append((f"connector{idx}", pname, 6.0, y0 + i * pitch, "left"))
            idx += 1
    if right_pins:
        y0 = (h - (len(right_pins) - 1) * pitch) / 2.0
        for i, pname in enumerate(right_pins):
            all_pins.append((f"connector{idx}", pname, w - 6.0, y0 + i * pitch, "right"))
            idx += 1
    if top_pins:
        x0 = (w - (len(top_pins) - 1) * pitch) / 2.0
        for i, pname in enumerate(top_pins):
            all_pins.append((f"connector{idx}", pname, x0 + i * pitch, 6.0, "top"))
            idx += 1
    if bottom_pins:
        x0 = (w - (len(bottom_pins) - 1) * pitch) / 2.0
        for i, pname in enumerate(bottom_pins):
            all_pins.append((f"connector{idx}", pname, x0 + i * pitch, h - 6.0, "bottom"))
            idx += 1

    # 1. Breadboard SVG
    bb_elems = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w/90.0:.4f}in" height="{h/90.0:.4f}in" viewBox="0 0 {w:.2f} {h:.2f}">',
        '  <g id="breadboard">',
        f'    <rect x="2" y="2" width="{w-4:.2f}" height="{h-4:.2f}" rx="4" ry="4" fill="{body_color}" stroke="#101820" stroke-width="1.5"/>',
        f'    <rect x="8" y="8" width="{w-16:.2f}" height="{h-16:.2f}" rx="2" ry="2" fill="{accent_color}" opacity="0.35"/>',
        f'    <text x="{w/2:.2f}" y="{h/2 - 2:.2f}" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#ffffff" text-anchor="middle">{label}</text>',
    ]
    if notes:
        bb_elems.append(
            f'    <text x="{w/2:.2f}" y="{h/2 + 8:.2f}" font-family="Arial, sans-serif" font-size="5.5" fill="#d0e0f0" text-anchor="middle">{notes}</text>'
        )

    for cid, pname, px, py, align in all_pins:
        bb_elems.append(
            f'    <circle id="{cid}pin" cx="{px:.2f}" cy="{py:.2f}" r="2.6" fill="#d4af37" stroke="#222222" stroke-width="0.8"/>'
        )
        if align == "left":
            tx, ty, anchor = px + 5.5, py + 2.0, "start"
        elif align == "right":
            tx, ty, anchor = px - 5.5, py + 2.0, "end"
        elif align == "top":
            tx, ty, anchor = px, py + 9.0, "middle"
        else:
            tx, ty, anchor = px, py - 5.5, "middle"
        bb_elems.append(
            f'    <text x="{tx:.2f}" y="{ty:.2f}" font-family="Arial, sans-serif" font-size="5.5" fill="#f0f4f8" text-anchor="{anchor}">{pname}</text>'
        )
    bb_elems.append("  </g>")
    bb_elems.append("</svg>")
    bb_svg = "\n".join(bb_elems).encode("utf-8")

    # 2. Schematic SVG
    sc_elems = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w/90.0:.4f}in" height="{h/90.0:.4f}in" viewBox="0 0 {w:.2f} {h:.2f}">',
        '  <g id="schematic">',
        f'    <rect x="10" y="10" width="{w-20:.2f}" height="{h-20:.2f}" fill="#ffffff" stroke="#000000" stroke-width="1.5"/>',
        f'    <text x="{w/2:.2f}" y="{h/2:.2f}" font-family="Arial, sans-serif" font-size="7" fill="#000000" text-anchor="middle">{label}</text>',
    ]
    for cid, pname, px, py, _ in all_pins:
        sc_elems.append(f'    <circle id="{cid}pin" cx="{px:.2f}" cy="{py:.2f}" r="2" fill="none" stroke="#000000" stroke-width="1"/>')
    sc_elems.append("  </g></svg>")
    sc_svg = "\n".join(sc_elems).encode("utf-8")

    # 3. PCB SVG
    pcb_elems = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w/90.0:.4f}in" height="{h/90.0:.4f}in" viewBox="0 0 {w:.2f} {h:.2f}">',
        '  <g id="silkscreen">',
        f'    <rect x="2" y="2" width="{w-4:.2f}" height="{h-4:.2f}" fill="none" stroke="#ffffff" stroke-width="1"/>',
        "  </g>",
        '  <g id="copper1"><g id="copper0">',
    ]
    for cid, pname, px, py, _ in all_pins:
        pcb_elems.append(f'    <circle id="{cid}pin" cx="{px:.2f}" cy="{py:.2f}" r="2.2" fill="none" stroke="#ffbf00" stroke-width="1.2"/>')
    pcb_elems.append("  </g></g></svg>")
    pcb_svg = "\n".join(pcb_elems).encode("utf-8")

    # 4. Icon SVG (same as breadboard)
    icon_svg = bb_svg

    # 5. .fzp XML
    fzp_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<module fritzingVersion="0.9.4b" moduleId="{part_id}">',
        f"  <title>{title}</title>",
        "  <author>Antigravity Fritzing Generator</author>",
        f"  <description>Custom Fritzing module for {title}. Approximate breadboard/schematic representation.</description>",
        "  <views>",
        f'    <iconView><layers image="icon/{part_id}.svg"><layer layerId="icon"/></layers></iconView>',
        f'    <breadboardView><layers image="breadboard/{part_id}.svg"><layer layerId="breadboard"/></layers></breadboardView>',
        f'    <schematicView><layers image="schematic/{part_id}.svg"><layer layerId="schematic"/></layers></schematicView>',
        f'    <pcbView><layers image="pcb/{part_id}.svg"><layer layerId="copper0"/><layer layerId="copper1"/><layer layerId="silkscreen"/></layers></pcbView>',
        "  </views>",
        "  <connectors>",
    ]
    connectors = {}
    pin_coords = {}
    for cid, pname, px, py, _ in all_pins:
        fzp_lines.append(f'    <connector id="{cid}" name="{pname}" type="male">')
        fzp_lines.append(f"      <description>{pname}</description>")
        fzp_lines.append("      <views>")
        fzp_lines.append(f'        <breadboardView><p layer="breadboard" svgId="{cid}pin"/></breadboardView>')
        fzp_lines.append(f'        <schematicView><p layer="schematic" svgId="{cid}pin"/></schematicView>')
        fzp_lines.append(f'        <pcbView><p layer="copper0" svgId="{cid}pin"/><p layer="copper1" svgId="{cid}pin"/></pcbView>')
        fzp_lines.append("      </views>")
        fzp_lines.append("    </connector>")
        connectors[cid] = {"name": pname, "layer": "breadboard", "svgId": f"{cid}pin"}
        pin_coords[cid] = (px, py)
    fzp_lines.append("  </connectors>")
    fzp_lines.append("</module>")
    fzp_bytes = "\n".join(fzp_lines).encode("utf-8")

    # Save to output/custom_parts/<part_id>/
    pdir = os.path.join(CUSTOM_PARTS_DIR, part_id)
    os.makedirs(pdir, exist_ok=True)
    with open(os.path.join(pdir, f"{part_id}.fzp"), "wb") as f:
        f.write(fzp_bytes)
    with open(os.path.join(pdir, f"{part_id}_breadboard.svg"), "wb") as f:
        f.write(bb_svg)
    with open(os.path.join(pdir, f"{part_id}_schematic.svg"), "wb") as f:
        f.write(sc_svg)
    with open(os.path.join(pdir, f"{part_id}_pcb.svg"), "wb") as f:
        f.write(pcb_svg)

    # Archive names inside .fzz
    fzp_arc = f"part.{part_id}.fzp"
    bundle = {
        fzp_arc: fzp_bytes,
        f"svg.breadboard.{part_id}.svg": bb_svg,
        f"svg.schematic.{part_id}.svg": sc_svg,
        f"svg.pcb.{part_id}.svg": pcb_svg,
        f"svg.icon.{part_id}.svg": icon_svg,
    }
    return PartDef(part_id, fzp_arc, title, connectors, pin_coords, w, h, bundle_files=bundle)
