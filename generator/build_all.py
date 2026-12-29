import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fzz_builder import FritzingProject
from parts_catalog import get_part

SRC_ROOT = r"C:\Users\Admin\Downloads\Antigravity_Fritzing_AutoBuild_Starter\source_code"
OUT_ROOT = r"C:\Users\Admin\Downloads\Antigravity_Fritzing_AutoBuild_Starter\output"

# Wire color palette
C_5V = "#cc1414"     # Red
C_3V3 = "#f28a00"    # Orange
C_GND = "#202020"    # Black
C_SIG = "#22aa44"    # Green
C_I2C = "#2266cc"    # Blue
C_ANA = "#8844cc"    # Purple
C_LOAD = "#e6b800"   # Yellow


def build_task_01():
    proj = FritzingProject("Task_01_Smart_Home_Automation")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_01", "Task_01.ino"))

    esp = proj.add_part("U1", get_part("esp32_devkit_v1"), 300, 180)
    ps5 = proj.add_part("PS1", get_part("dc_supply_5v"), 40, 140)
    dht = proj.add_part("DHT1", get_part("dht22"), 560, 80)
    r_pull = proj.add_part("R1_10k", get_part("resistor_10k"), 520, 180)
    pir = proj.add_part("PIR1", get_part("pir_hcsr501"), 40, 260)
    ldr = proj.add_part("LDR1", get_part("ldr"), 80, 420)
    r_ldr = proj.add_part("R2_10k", get_part("resistor_10k"), 160, 420)
    rel = proj.add_part("REL1", get_part("relay_4ch"), 540, 280)
    ps_load = proj.add_part("PS_LOAD", get_part("dc_supply_load"), 540, 450)
    fan = proj.add_part("FAN1", get_part("dc_fan"), 760, 240)
    lamp = proj.add_part("LAMP1", get_part("dc_lamp"), 760, 350)

    proj.connect(ps5, "V+", esp, "VIN", C_5V)
    proj.connect(ps5, "V+", pir, "VCC", C_5V)
    proj.connect(ps5, "V+", rel, "VCC", C_5V)
    proj.connect(ps5, "V-", esp, "GND", C_GND)
    proj.connect(pir, "GND", esp, "GND", C_GND)
    proj.connect(rel, "GND", esp, "GND", C_GND)

    proj.connect(esp, "3V3", dht, "VCC", C_3V3)
    proj.connect(esp, "3V3", r_pull, "pin 0", C_3V3)
    proj.connect(esp, "GPIO4", dht, "DATA", C_SIG)
    proj.connect(dht, "DATA", r_pull, "pin 1", C_SIG)
    proj.connect(dht, "GND", esp, "GND", C_GND)

    proj.connect(pir, "OUT", esp, "GPIO27", C_SIG)

    proj.connect(esp, "3V3", ldr, "pin 0", C_3V3)
    proj.connect(ldr, "pin 1", esp, "GPIO34", C_ANA)
    proj.connect(ldr, "pin 1", r_ldr, "pin 0", C_ANA)
    proj.connect(r_ldr, "pin 1", esp, "GND", C_GND)

    proj.connect(esp, "GPIO16", rel, "IN1", C_SIG)
    proj.connect(esp, "GPIO17", rel, "IN2", C_SIG)
    proj.connect(esp, "GPIO18", rel, "IN3", C_SIG)
    proj.connect(esp, "GPIO19", rel, "IN4", C_SIG)

    proj.connect(ps_load, "V+", rel, "COM1", C_LOAD)
    proj.connect(ps_load, "V+", rel, "COM2", C_LOAD)
    proj.connect(rel, "NO1", fan, "V+", C_LOAD)
    proj.connect(rel, "NO2", lamp, "V+", C_LOAD)
    proj.connect(fan, "V-", ps_load, "V-", C_GND)
    proj.connect(lamp, "V-", ps_load, "V-", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_01_Smart_Home_Automation.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_02():
    proj = FritzingProject("Task_02_Automatic_Vehicle_Parking")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_02", "Task_02.ino"))

    mega = proj.add_part("U1", get_part("mega"), 280, 180)
    ir1 = proj.add_part("IR_ENTRY", get_part("ir_sensor"), 50, 60)
    ir2 = proj.add_part("IR_EXIT", get_part("ir_sensor"), 50, 160)
    ir3 = proj.add_part("IR_BAY1", get_part("ir_sensor"), 50, 260)
    ir4 = proj.add_part("IR_BAY2", get_part("ir_sensor"), 50, 360)
    us1 = proj.add_part("US1", get_part("hcsr04"), 680, 60)
    us2 = proj.add_part("US2", get_part("hcsr04"), 680, 190)
    srv1 = proj.add_part("SRV_ENTRY", get_part("servo"), 680, 330)
    srv2 = proj.add_part("SRV_EXIT", get_part("servo"), 680, 420)
    ps_srv = proj.add_part("PS_SERVO", get_part("dc_supply_5v"), 460, 450)
    lcd = proj.add_part("LCD1", get_part("lcd_i2c"), 280, 450)

    for ir, pin in [(ir1, "D22"), (ir2, "D23"), (ir3, "D24"), (ir4, "D25")]:
        proj.connect(mega, "5V", ir, "VCC", C_5V)
        proj.connect(mega, "GND", ir, "GND", C_GND)
        proj.connect(ir, "OUT", mega, pin, C_SIG)

    for us, tpin, epin in [(us1, "D26", "D27"), (us2, "D28", "D29")]:
        proj.connect(mega, "5V", us, "VCC", C_5V)
        proj.connect(mega, "GND", us, "GND", C_GND)
        proj.connect(mega, tpin, us, "TRIG", C_SIG)
        proj.connect(us, "ECHO", mega, epin, C_SIG)

    proj.connect(ps_srv, "V+", srv1, "Vcc", C_5V)
    proj.connect(ps_srv, "V+", srv2, "Vcc", C_5V)
    proj.connect(ps_srv, "V-", mega, "GND", C_GND)
    proj.connect(srv1, "gnd", mega, "GND", C_GND)
    proj.connect(srv2, "gnd", mega, "GND", C_GND)
    proj.connect(mega, "D6", srv1, "pulse", C_SIG)
    proj.connect(mega, "D7", srv2, "pulse", C_SIG)

    proj.connect(mega, "5V", lcd, "VCC", C_5V)
    proj.connect(mega, "GND", lcd, "GND", C_GND)
    proj.connect(mega, "D20", lcd, "SDA", C_I2C)
    proj.connect(mega, "D21", lcd, "SCL", C_I2C)

    out_path = os.path.join(OUT_ROOT, "Task_02_Automatic_Vehicle_Parking.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_03():
    proj = FritzingProject("Task_03_Smart_Agriculture")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_03", "Task_03.ino"))

    esp = proj.add_part("U1", get_part("esp32_devkit_v1"), 320, 180)
    ps5 = proj.add_part("PS1", get_part("dc_supply_5v"), 40, 100)
    moist = proj.add_part("MOIST1", get_part("soil_moisture"), 40, 210)
    rain = proj.add_part("RAIN1", get_part("rain_sensor"), 40, 320)
    ph = proj.add_part("PH1", get_part("ph_sensor"), 40, 440)
    r_div1 = proj.add_part("R2_10k", get_part("resistor_10k"), 180, 440)
    r_div2 = proj.add_part("R3_20k", get_part("resistor_20k"), 240, 480)
    dht = proj.add_part("DHT1", get_part("dht22"), 560, 60)
    r_pull = proj.add_part("R1_10k", get_part("resistor_10k"), 520, 160)
    oled = proj.add_part("OLED1", get_part("oled_ssd1306"), 560, 200)
    rel = proj.add_part("REL1", get_part("relay_1ch"), 560, 330)
    ps_pump = proj.add_part("PS_PUMP", get_part("dc_supply_load"), 560, 450)
    pump = proj.add_part("PUMP1", get_part("water_pump"), 760, 340)
    diode = proj.add_part("D1_1N4007", get_part("diode_1n4001"), 760, 450)

    proj.connect(ps5, "V+", esp, "VIN", C_5V)
    proj.connect(ps5, "V+", ph, "VCC", C_5V)
    proj.connect(ps5, "V+", rel, "VCC", C_5V)
    proj.connect(ps5, "V-", esp, "GND", C_GND)

    proj.connect(esp, "3V3", moist, "VCC", C_3V3)
    proj.connect(esp, "3V3", rain, "VCC", C_3V3)
    proj.connect(esp, "3V3", dht, "VCC", C_3V3)
    proj.connect(esp, "3V3", r_pull, "pin 0", C_3V3)
    proj.connect(esp, "3V3", oled, "VCC", C_3V3)

    proj.connect(moist, "AO", esp, "GPIO34", C_ANA)
    proj.connect(rain, "DO", esp, "GPIO27", C_SIG)
    proj.connect(dht, "DATA", esp, "GPIO4", C_SIG)
    proj.connect(dht, "DATA", r_pull, "pin 1", C_SIG)

    # pH 5V->3.3V divider
    proj.connect(ph, "AO", r_div1, "pin 0", C_ANA)
    proj.connect(r_div1, "pin 1", esp, "GPIO35", C_ANA)
    proj.connect(r_div1, "pin 1", r_div2, "pin 0", C_ANA)
    proj.connect(r_div2, "pin 1", esp, "GND", C_GND)

    proj.connect(esp, "GPIO21", oled, "SDA", C_I2C)
    proj.connect(esp, "GPIO22", oled, "SCL", C_I2C)
    proj.connect(esp, "GPIO26", rel, "IN", C_SIG)

    proj.connect(ps_pump, "V+", rel, "COM", C_LOAD)
    proj.connect(rel, "NO", pump, "pin 1", C_LOAD)
    proj.connect(pump, "pin 1", diode, "cathode", C_LOAD)
    proj.connect(pump, "pin 2", ps_pump, "V-", C_GND)
    proj.connect(diode, "anode", ps_pump, "V-", C_GND)

    for part, gpin in [(moist, "GND"), (rain, "GND"), (ph, "GND"), (dht, "GND"), (oled, "GND"), (rel, "GND")]:
        proj.connect(part, gpin, esp, "GND", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_03_Smart_Agriculture.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_04():
    proj = FritzingProject("Task_04_RFID_Door_Security")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_04", "Task_04.ino"))

    uno = proj.add_part("U1", get_part("uno"), 300, 180)
    llc = proj.add_part("LLC1", get_part("llc"), 540, 80)
    rfid = proj.add_part("RFID1", get_part("rfid_rc522"), 720, 60)
    kp = proj.add_part("KP1", get_part("keypad_4x4"), 60, 80)
    fp = proj.add_part("FP1", get_part("fingerprint"), 60, 260)
    lcd = proj.add_part("LCD1", get_part("lcd_i2c"), 60, 410)
    srv = proj.add_part("SRV1", get_part("servo"), 540, 260)
    ps_srv = proj.add_part("PS_SERVO", get_part("dc_supply_5v"), 720, 260)
    r_red = proj.add_part("R1_220", get_part("resistor_220"), 540, 360)
    led_r = proj.add_part("LED_R", get_part("led_5mm"), 640, 360)
    r_grn = proj.add_part("R2_220", get_part("resistor_220"), 540, 420)
    led_g = proj.add_part("LED_G", get_part("led_5mm"), 640, 420)
    r_buz = proj.add_part("R3_1k", get_part("resistor_1k"), 540, 480)
    q1 = proj.add_part("Q1_NPN", get_part("npn"), 640, 480)
    buz = proj.add_part("BUZ1", get_part("buzzer"), 740, 460)

    # Power
    proj.connect(uno, "3V3", llc, "LV", C_3V3)
    proj.connect(uno, "3V3", rfid, "3.3V", C_3V3)
    proj.connect(uno, "5V", llc, "HV", C_5V)
    proj.connect(uno, "5V", fp, "VCC", C_5V)
    proj.connect(uno, "5V", lcd, "VCC", C_5V)
    proj.connect(uno, "5V", buz, "pos", C_5V)

    # RC522 via Logic Level Converter
    proj.connect(uno, "D10", llc, "TX_HV", C_I2C)
    proj.connect(llc, "TX_LV", rfid, "SDA", C_I2C)
    proj.connect(uno, "D13", llc, "TX2_HV", C_I2C)
    proj.connect(llc, "TX2_LV", rfid, "SCK", C_I2C)
    proj.connect(uno, "D11", llc, "RX_HV", C_I2C)
    proj.connect(llc, "RX_LV", rfid, "MOSI", C_I2C)
    proj.connect(uno, "D9", llc, "RX2_HV", C_I2C)
    proj.connect(llc, "RX2_LV", rfid, "RST", C_I2C)
    proj.connect(rfid, "MISO", uno, "D12", C_I2C)

    # Keypad
    for kpin, upin in [("R1", "D2"), ("R2", "D3"), ("R3", "D4"), ("R4", "D5"), ("C1", "D6"), ("C2", "D7"), ("C3", "D8"), ("C4", "A2")]:
        proj.connect(uno, upin, kp, kpin, C_SIG)

    # Fingerprint
    proj.connect(fp, "TX", uno, "A0", C_I2C)
    proj.connect(uno, "A1", fp, "RX", C_I2C)

    # I2C LCD
    proj.connect(uno, "A4/SDA", lcd, "SDA", C_I2C)
    proj.connect(uno, "A5/SCL", lcd, "SCL", C_I2C)

    # Servo
    proj.connect(uno, "A3", srv, "pulse", C_SIG)
    proj.connect(ps_srv, "V+", srv, "Vcc", C_5V)
    proj.connect(ps_srv, "V-", uno, "GND", C_GND)
    proj.connect(srv, "gnd", uno, "GND", C_GND)

    # D0 Red LED, D1 Green LED + Transistor Buzzer
    proj.connect(uno, "D0", r_red, "pin 0", C_SIG)
    proj.connect(r_red, "pin 1", led_r, "anode", C_SIG)
    proj.connect(led_r, "cathode", uno, "GND", C_GND)

    proj.connect(uno, "D1", r_grn, "pin 0", C_SIG)
    proj.connect(r_grn, "pin 1", led_g, "anode", C_SIG)
    proj.connect(led_g, "cathode", uno, "GND", C_GND)

    proj.connect(uno, "D1", r_buz, "pin 0", C_SIG)
    proj.connect(r_buz, "pin 1", q1, "B", C_SIG)
    proj.connect(buz, "neg", q1, "C", C_SIG)
    proj.connect(q1, "E", uno, "GND", C_GND)

    for part, gpin in [(llc, "GND"), (rfid, "GND"), (fp, "GND"), (lcd, "GND")]:
        proj.connect(part, gpin, uno, "GND", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_04_RFID_Door_Security.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_05():
    proj = FritzingProject("Task_05_Obstacle_Avoiding_Robot")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_05", "Task_05.ino"))

    mega = proj.add_part("U1", get_part("mega"), 300, 180)
    bat = proj.add_part("BAT1", get_part("battery_pack"), 40, 60)
    reg = proj.add_part("REG1", get_part("vreg_5v"), 40, 160)
    drv = proj.add_part("DRV1", get_part("l298n"), 60, 280)
    m1 = proj.add_part("M1_LF", get_part("dc_motor"), 240, 440)
    m2 = proj.add_part("M2_LR", get_part("dc_motor"), 320, 440)
    m3 = proj.add_part("M3_RF", get_part("dc_motor"), 400, 440)
    m4 = proj.add_part("M4_RR", get_part("dc_motor"), 480, 440)
    us_f = proj.add_part("US_F", get_part("hcsr04"), 680, 40)
    us_l = proj.add_part("US_L", get_part("hcsr04"), 680, 130)
    us_r = proj.add_part("US_R", get_part("hcsr04"), 680, 220)
    ir_l = proj.add_part("IR_L", get_part("ir_sensor"), 680, 310)
    ir_r = proj.add_part("IR_R", get_part("ir_sensor"), 680, 390)
    srv = proj.add_part("SRV1", get_part("servo"), 680, 480)
    mpu = proj.add_part("MPU1", get_part("mpu6050"), 480, 60)
    bt = proj.add_part("BT1", get_part("hc05"), 480, 220)
    r1 = proj.add_part("R1_1k", get_part("resistor_1k"), 480, 330)
    r2 = proj.add_part("R2_2k", get_part("resistor_2k"), 560, 330)

    proj.connect(bat, "+", drv, "VMS", C_LOAD)
    proj.connect(bat, "+", reg, "IN", C_LOAD)
    proj.connect(bat, "-", drv, "GND", C_GND)
    proj.connect(reg, "GND", mega, "GND", C_GND)
    proj.connect(reg, "OUT", mega, "5V", C_5V)
    proj.connect(reg, "OUT", srv, "Vcc", C_5V)

    for mpin, dpin in [("D5", "ENA"), ("D22", "IN1"), ("D23", "IN2"), ("D6", "ENB"), ("D24", "IN3"), ("D25", "IN4")]:
        proj.connect(mega, mpin, drv, dpin, C_SIG)
    proj.connect(drv, "GND", mega, "GND", C_GND)

    for m in (m1, m2):
        proj.connect(drv, "OUT1", m, "pin 1", C_LOAD)
        proj.connect(drv, "OUT2", m, "pin 2", C_LOAD)
    for m in (m3, m4):
        proj.connect(drv, "OUT3", m, "pin 1", C_LOAD)
        proj.connect(drv, "OUT4", m, "pin 2", C_LOAD)

    for us, tp, ep in [(us_f, "D30", "D31"), (us_l, "D32", "D33"), (us_r, "D34", "D35")]:
        proj.connect(mega, "5V", us, "VCC", C_5V)
        proj.connect(mega, "GND", us, "GND", C_GND)
        proj.connect(mega, tp, us, "TRIG", C_SIG)
        proj.connect(us, "ECHO", mega, ep, C_SIG)

    for ir, p in [(ir_l, "D36"), (ir_r, "D37")]:
        proj.connect(mega, "5V", ir, "VCC", C_5V)
        proj.connect(mega, "GND", ir, "GND", C_GND)
        proj.connect(ir, "OUT", mega, p, C_SIG)

    proj.connect(mega, "D9", srv, "pulse", C_SIG)
    proj.connect(srv, "gnd", mega, "GND", C_GND)

    proj.connect(mega, "5V", mpu, "VCC", C_5V)
    proj.connect(mega, "GND", mpu, "GND", C_GND)
    proj.connect(mega, "D20", mpu, "SDA", C_I2C)
    proj.connect(mega, "D21", mpu, "SCL", C_I2C)

    proj.connect(mega, "5V", bt, "VCC", C_5V)
    proj.connect(mega, "GND", bt, "GND", C_GND)
    proj.connect(bt, "TXD", mega, "D19", C_I2C)
    proj.connect(mega, "D18", r1, "pin 0", C_I2C)
    proj.connect(r1, "pin 1", bt, "RXD", C_I2C)
    proj.connect(r1, "pin 1", r2, "pin 0", C_I2C)
    proj.connect(r2, "pin 1", mega, "GND", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_05_Obstacle_Avoiding_Robot.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_06():
    proj = FritzingProject("Task_06_Solar_Tracking")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_06", "Task_06.ino"))

    uno = proj.add_part("U1", get_part("uno"), 300, 180)
    ldr_tl = proj.add_part("LDR_TL", get_part("ldr"), 40, 60)
    r_tl = proj.add_part("R1_10k", get_part("resistor_10k"), 120, 60)
    ldr_tr = proj.add_part("LDR_TR", get_part("ldr"), 40, 130)
    r_tr = proj.add_part("R2_10k", get_part("resistor_10k"), 120, 130)
    ldr_bl = proj.add_part("LDR_BL", get_part("ldr"), 40, 200)
    r_bl = proj.add_part("R3_10k", get_part("resistor_10k"), 120, 200)
    ldr_br = proj.add_part("LDR_BR", get_part("ldr"), 40, 270)
    r_br = proj.add_part("R4_10k", get_part("resistor_10k"), 120, 270)

    srv_az = proj.add_part("SRV_AZ", get_part("servo"), 40, 360)
    srv_el = proj.add_part("SRV_EL", get_part("servo"), 40, 440)
    ps_srv = proj.add_part("PS_SERVO", get_part("dc_supply_5v"), 180, 420)

    lcd = proj.add_part("LCD1", get_part("lcd_i2c"), 540, 60)
    ina = proj.add_part("INA1", get_part("ina219"), 540, 180)
    scc = proj.add_part("SCC1", get_part("solar_controller"), 540, 310)
    sol = proj.add_part("SOL1", get_part("solar_panel"), 740, 180)
    fuse = proj.add_part("F1_FUSE", get_part("fuse"), 740, 320)
    bat = proj.add_part("BAT1", get_part("battery_pack"), 740, 400)
    load = proj.add_part("LOAD1", get_part("dc_lamp"), 540, 450)

    for ldr, r, apin in [(ldr_tl, r_tl, "A0"), (ldr_tr, r_tr, "A1"), (ldr_bl, r_bl, "A2"), (ldr_br, r_br, "A3")]:
        proj.connect(uno, "5V", ldr, "pin 0", C_5V)
        proj.connect(ldr, "pin 1", uno, apin, C_ANA)
        proj.connect(ldr, "pin 1", r, "pin 0", C_ANA)
        proj.connect(r, "pin 1", uno, "GND", C_GND)

    proj.connect(uno, "D9", srv_az, "pulse", C_SIG)
    proj.connect(uno, "D10", srv_el, "pulse", C_SIG)
    proj.connect(ps_srv, "V+", srv_az, "Vcc", C_5V)
    proj.connect(ps_srv, "V+", srv_el, "Vcc", C_5V)
    proj.connect(ps_srv, "V-", uno, "GND", C_GND)
    proj.connect(srv_az, "gnd", uno, "GND", C_GND)
    proj.connect(srv_el, "gnd", uno, "GND", C_GND)

    for mod in (lcd, ina):
        proj.connect(uno, "5V", mod, "VCC", C_5V)
        proj.connect(uno, "GND", mod, "GND", C_GND)
        proj.connect(uno, "A4/SDA", mod, "SDA", C_I2C)
        proj.connect(uno, "A5/SCL", mod, "SCL", C_I2C)

    proj.connect(sol, "Connector 1", scc, "PV+", C_LOAD)
    proj.connect(sol, "Connector 2", scc, "PV-", C_GND)
    proj.connect(scc, "BAT+", fuse, "pin0", C_LOAD)
    proj.connect(fuse, "pin1", bat, "+", C_LOAD)
    proj.connect(scc, "BAT-", bat, "-", C_GND)
    proj.connect(scc, "LOAD+", ina, "VIN+", C_LOAD)
    proj.connect(ina, "VIN-", load, "V+", C_LOAD)
    proj.connect(scc, "LOAD-", load, "V-", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_06_Solar_Tracking.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_07():
    proj = FritzingProject("Task_07_Industrial_Safety")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_07", "Task_07.ino"))

    esp = proj.add_part("U1", get_part("esp32_devkit_v1"), 320, 180)
    ps5 = proj.add_part("PS1", get_part("dc_supply_5v"), 40, 60)
    mq2 = proj.add_part("MQ2", get_part("mq2"), 40, 150)
    r1 = proj.add_part("R1_10k", get_part("resistor_10k"), 160, 160)
    r2 = proj.add_part("R2_20k", get_part("resistor_20k"), 220, 190)
    mq7 = proj.add_part("MQ7", get_part("mq7"), 40, 270)
    r3 = proj.add_part("R3_10k", get_part("resistor_10k"), 160, 270)
    r4 = proj.add_part("R4_20k", get_part("resistor_20k"), 220, 300)
    flame = proj.add_part("FLAME1", get_part("flame"), 40, 380)
    vib = proj.add_part("VIB1", get_part("sw420"), 40, 470)

    dht = proj.add_part("DHT1", get_part("dht22"), 560, 60)
    r_pull = proj.add_part("R5_10k", get_part("resistor_10k"), 520, 150)
    oled = proj.add_part("OLED1", get_part("oled_ssd1306"), 560, 190)
    r_buz = proj.add_part("R6_1k", get_part("resistor_1k"), 520, 290)
    q1 = proj.add_part("Q1_NPN", get_part("npn"), 600, 290)
    buz = proj.add_part("BUZ1", get_part("buzzer"), 690, 270)
    rel = proj.add_part("REL1", get_part("relay_1ch"), 560, 370)
    ps_load = proj.add_part("PS_LOAD", get_part("dc_supply_load"), 560, 480)
    fan = proj.add_part("FAN1", get_part("dc_fan"), 750, 380)

    proj.connect(ps5, "V+", esp, "VIN", C_5V)
    proj.connect(ps5, "V+", mq2, "VCC", C_5V)
    proj.connect(ps5, "V+", mq7, "VCC", C_5V)
    proj.connect(ps5, "V+", rel, "VCC", C_5V)
    proj.connect(ps5, "V+", buz, "pos", C_5V)
    proj.connect(ps5, "V-", esp, "GND", C_GND)

    for p3 in (flame, vib, dht, oled):
        proj.connect(esp, "3V3", p3, "VCC", C_3V3)
    proj.connect(esp, "3V3", r_pull, "pin 0", C_3V3)

    # MQ-2 & MQ-7 5V->3.3V ADC dividers
    proj.connect(mq2, "AO", r1, "pin 0", C_ANA)
    proj.connect(r1, "pin 1", esp, "GPIO34", C_ANA)
    proj.connect(r1, "pin 1", r2, "pin 0", C_ANA)
    proj.connect(r2, "pin 1", esp, "GND", C_GND)

    proj.connect(mq7, "AO", r3, "pin 0", C_ANA)
    proj.connect(r3, "pin 1", esp, "GPIO35", C_ANA)
    proj.connect(r3, "pin 1", r4, "pin 0", C_ANA)
    proj.connect(r4, "pin 1", esp, "GND", C_GND)

    proj.connect(flame, "DO", esp, "GPIO27", C_SIG)
    proj.connect(vib, "DO", esp, "GPIO26", C_SIG)
    proj.connect(dht, "DATA", esp, "GPIO4", C_SIG)
    proj.connect(dht, "DATA", r_pull, "pin 1", C_SIG)

    proj.connect(esp, "GPIO21", oled, "SDA", C_I2C)
    proj.connect(esp, "GPIO22", oled, "SCL", C_I2C)

    proj.connect(esp, "GPIO25", r_buz, "pin 0", C_SIG)
    proj.connect(r_buz, "pin 1", q1, "B", C_SIG)
    proj.connect(buz, "neg", q1, "C", C_SIG)
    proj.connect(q1, "E", esp, "GND", C_GND)

    proj.connect(esp, "GPIO16", rel, "IN", C_SIG)
    proj.connect(ps_load, "V+", rel, "COM", C_LOAD)
    proj.connect(rel, "NO", fan, "V+", C_LOAD)
    proj.connect(fan, "V-", ps_load, "V-", C_GND)

    for p in (mq2, mq7, flame, vib, dht, oled, rel):
        proj.connect(p, "GND", esp, "GND", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_07_Industrial_Safety.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_08():
    proj = FritzingProject("Task_08_GPS_GSM_Tracking")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_08", "Task_08.ino"))

    mega = proj.add_part("U1", get_part("mega"), 300, 180)
    bat = proj.add_part("BAT1", get_part("battery_pack"), 40, 60)
    buck = proj.add_part("BUCK1", get_part("lm2596"), 40, 160)
    c1 = proj.add_part("C1_1000uF", get_part("cap_electrolytic"), 180, 160)
    c2 = proj.add_part("C2_100nF", get_part("cap_ceramic"), 220, 160)
    gsm = proj.add_part("GSM1", get_part("sim800l"), 40, 280)
    gps = proj.add_part("GPS1", get_part("neo6m_gps"), 40, 400)
    llc = proj.add_part("LLC1", get_part("llc"), 180, 340)
    oled = proj.add_part("OLED1", get_part("oled_ssd1306"), 580, 80)
    mpu = proj.add_part("MPU1", get_part("mpu6050"), 580, 190)
    btn = proj.add_part("BTN_SOS", get_part("pushbutton"), 580, 310)
    r_buz = proj.add_part("R1_1k", get_part("resistor_1k"), 560, 400)
    q1 = proj.add_part("Q1_NPN", get_part("npn"), 640, 400)
    buz = proj.add_part("BUZ1", get_part("buzzer"), 720, 380)

    proj.connect(bat, "+", buck, "IN+", C_LOAD)
    proj.connect(bat, "-", buck, "IN-", C_GND)
    proj.connect(buck, "OUT+", gsm, "VCC", C_5V)
    proj.connect(buck, "OUT+", c1, "+", C_5V)
    proj.connect(buck, "OUT+", c2, "0", C_5V)
    proj.connect(buck, "OUT-", gsm, "GND", C_GND)
    proj.connect(c1, "-", mega, "GND", C_GND)
    proj.connect(c2, "1", mega, "GND", C_GND)
    proj.connect(gsm, "GND", mega, "GND", C_GND)

    proj.connect(mega, "5V", llc, "HV", C_5V)
    proj.connect(mega, "3V3", llc, "LV", C_3V3)
    proj.connect(mega, "5V", gps, "VCC", C_5V)
    proj.connect(mega, "5V", oled, "VCC", C_5V)
    proj.connect(mega, "5V", mpu, "VCC", C_5V)
    proj.connect(mega, "5V", buz, "pos", C_5V)

    proj.connect(gps, "TX", mega, "D19", C_I2C)
    proj.connect(mega, "D18", llc, "TX_HV", C_I2C)
    proj.connect(llc, "TX_LV", gps, "RX", C_I2C)

    proj.connect(gsm, "TXD", mega, "D17", C_I2C)
    proj.connect(mega, "D16", llc, "TX2_HV", C_I2C)
    proj.connect(llc, "TX2_LV", gsm, "RXD", C_I2C)

    proj.connect(mega, "D20", oled, "SDA", C_I2C)
    proj.connect(mega, "D21", oled, "SCL", C_I2C)
    proj.connect(mega, "D20", mpu, "SDA", C_I2C)
    proj.connect(mega, "D21", mpu, "SCL", C_I2C)

    proj.connect(mega, "D22", btn, "Pin 1", C_SIG)
    proj.connect(btn, "Pin 3", mega, "GND", C_GND)

    proj.connect(mega, "D23", r_buz, "pin 0", C_SIG)
    proj.connect(r_buz, "pin 1", q1, "B", C_SIG)
    proj.connect(buz, "neg", q1, "C", C_SIG)
    proj.connect(q1, "E", mega, "GND", C_GND)

    for p in (gps, llc, oled, mpu):
        proj.connect(p, "GND", mega, "GND", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_08_GPS_GSM_Tracking.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_09():
    proj = FritzingProject("Task_09_CAN_Bus_Monitoring")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_09", "Transmitter.ino"), "Transmitter.ino")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_10", "Receiver.ino"), "Receiver.ino")

    u1 = proj.add_part("U1_TX", get_part("uno"), 160, 180)
    can1 = proj.add_part("CAN1", get_part("mcp2515"), 420, 160)
    r_term1 = proj.add_part("R_TERM1_120", get_part("resistor_120"), 540, 120)
    temp1 = proj.add_part("TEMP1", get_part("ds18b20"), 40, 60)
    r_pull = proj.add_part("R1_4k7", get_part("resistor_4k7"), 120, 60)
    hall = proj.add_part("HALL1", get_part("hall_sensor"), 40, 180)
    pot = proj.add_part("POT1", get_part("potentiometer"), 40, 320)

    can2 = proj.add_part("CAN2", get_part("mcp2515"), 640, 160)
    r_term2 = proj.add_part("R_TERM2_120", get_part("resistor_120"), 540, 260)
    u2 = proj.add_part("U2_RX", get_part("uno"), 860, 180)
    lcd = proj.add_part("LCD1", get_part("lcd_i2c"), 860, 420)
    buz = proj.add_part("BUZ1", get_part("buzzer"), 660, 320)
    r_led_r = proj.add_part("R2_220", get_part("resistor_220"), 640, 390)
    led_r = proj.add_part("LED_R", get_part("led_5mm"), 720, 390)
    r_led_y = proj.add_part("R3_220", get_part("resistor_220"), 640, 440)
    led_y = proj.add_part("LED_Y", get_part("led_5mm"), 720, 440)
    r_led_g = proj.add_part("R4_220", get_part("resistor_220"), 640, 490)
    led_g = proj.add_part("LED_G", get_part("led_5mm"), 720, 490)

    # UNO #1 TX
    for p, vp, gp in [(can1, "VCC", "GND"), (temp1, "VDD", "GND"), (hall, "VCC", "GND")]:
        proj.connect(u1, "5V", p, vp, C_5V)
        proj.connect(u1, "GND", p, gp, C_GND)
    proj.connect(u1, "5V", r_pull, "pin 0", C_5V)
    proj.connect(u1, "D3", temp1, "DATA", C_SIG)
    proj.connect(temp1, "DATA", r_pull, "pin 1", C_SIG)
    proj.connect(hall, "OUT", u1, "D2", C_SIG)
    proj.connect(u1, "5V", pot, "leg1", C_5V)
    proj.connect(pot, "wiper", u1, "A0", C_ANA)
    proj.connect(pot, "leg2", u1, "GND", C_GND)
    for up, cp in [("D10", "CS"), ("D11", "MOSI"), ("D12", "MISO"), ("D13", "SCK")]:
        proj.connect(u1, up, can1, cp, C_I2C)

    # CAN Bus + 120-ohm Terminators
    proj.connect(can1, "CANH", can2, "CANH", C_LOAD)
    proj.connect(can1, "CANL", can2, "CANL", C_SIG)
    proj.connect(can1, "CANH", r_term1, "pin 0", C_LOAD)
    proj.connect(can1, "CANL", r_term1, "pin 1", C_SIG)
    proj.connect(can2, "CANH", r_term2, "pin 0", C_LOAD)
    proj.connect(can2, "CANL", r_term2, "pin 1", C_SIG)
    proj.connect(u1, "GND", u2, "GND", C_GND)

    # UNO #2 RX
    proj.connect(u2, "5V", can2, "VCC", C_5V)
    proj.connect(u2, "GND", can2, "GND", C_GND)
    for up, cp in [("D10", "CS"), ("D11", "MOSI"), ("D12", "MISO"), ("D13", "SCK"), ("D2", "INT")]:
        proj.connect(u2, up, can2, cp, C_I2C)

    proj.connect(u2, "5V", lcd, "VCC", C_5V)
    proj.connect(u2, "GND", lcd, "GND", C_GND)
    proj.connect(u2, "A4/SDA", lcd, "SDA", C_I2C)
    proj.connect(u2, "A5/SCL", lcd, "SCL", C_I2C)

    proj.connect(u2, "D3", buz, "pos", C_SIG)
    proj.connect(buz, "neg", u2, "GND", C_GND)

    for up, r, led in [("D4", r_led_r, led_r), ("D5", r_led_y, led_y), ("D6", r_led_g, led_g)]:
        proj.connect(u2, up, r, "pin 0", C_SIG)
        proj.connect(r, "pin 1", led, "anode", C_SIG)
        proj.connect(led, "cathode", u2, "GND", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_09_CAN_Bus_Monitoring.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


def build_task_10():
    proj = FritzingProject("Task_10_Smart_Energy_Management")
    proj.add_ino(os.path.join(SRC_ROOT, "Task_11", "Task_11.ino"), "Task_11.ino")

    esp = proj.add_part("U1", get_part("esp32_devkit_v1"), 320, 180)
    ps12 = proj.add_part("PS12V", get_part("dc_supply_12v"), 40, 40)
    buck = proj.add_part("BUCK1", get_part("lm2596"), 40, 130)
    ina1 = proj.add_part("INA1_0x40", get_part("ina219"), 560, 40)
    ina2 = proj.add_part("INA2_0x41", get_part("ina219"), 560, 140)
    oled = proj.add_part("OLED1", get_part("oled_ssd1306"), 40, 240)
    rtc = proj.add_part("RTC1", get_part("ds3231"), 40, 340)
    sd = proj.add_part("SD1", get_part("microsd"), 40, 440)
    rel = proj.add_part("REL1", get_part("relay_4ch"), 560, 270)
    fan = proj.add_part("FAN1", get_part("dc_fan"), 760, 180)
    lamp1 = proj.add_part("LAMP1", get_part("dc_lamp"), 760, 280)
    lamp2 = proj.add_part("LAMP2", get_part("dc_lamp"), 760, 380)
    b1 = proj.add_part("BTN_FAN", get_part("pushbutton"), 200, 420)
    b2 = proj.add_part("BTN_L1", get_part("pushbutton"), 270, 420)
    b3 = proj.add_part("BTN_L2", get_part("pushbutton"), 340, 420)
    r_buz = proj.add_part("R1_1k", get_part("resistor_1k"), 420, 420)
    q1 = proj.add_part("Q1_NPN", get_part("npn"), 490, 420)
    buz = proj.add_part("BUZ1", get_part("buzzer"), 560, 440)

    proj.connect(ps12, "V+", buck, "IN+", C_LOAD)
    proj.connect(ps12, "V-", buck, "IN-", C_GND)
    proj.connect(buck, "OUT+", esp, "VIN", C_5V)
    proj.connect(buck, "OUT+", rel, "VCC", C_5V)
    proj.connect(buck, "OUT+", buz, "pos", C_5V)
    proj.connect(buck, "OUT-", esp, "GND", C_GND)

    for m in (ina1, ina2, oled, rtc, sd):
        proj.connect(esp, "3V3", m, "VCC", C_3V3)
        proj.connect(m, "GND", esp, "GND", C_GND)

    for m in (ina1, ina2, oled, rtc):
        proj.connect(esp, "GPIO21", m, "SDA", C_I2C)
        proj.connect(esp, "GPIO22", m, "SCL", C_I2C)

    proj.connect(esp, "GPIO5", sd, "CS", C_I2C)
    proj.connect(esp, "GPIO18", sd, "SCK", C_I2C)
    proj.connect(sd, "MISO", esp, "GPIO19", C_I2C)
    proj.connect(esp, "GPIO23", sd, "MOSI", C_I2C)

    proj.connect(esp, "GPIO16", rel, "IN1", C_SIG)
    proj.connect(esp, "GPIO17", rel, "IN2", C_SIG)
    proj.connect(esp, "GPIO25", rel, "IN3", C_SIG)
    proj.connect(esp, "GPIO26", rel, "IN4", C_SIG)

    for b, gp in [(b1, "GPIO32"), (b2, "GPIO33"), (b3, "GPIO27")]:
        proj.connect(esp, gp, b, "Pin 1", C_SIG)
        proj.connect(b, "Pin 3", esp, "GND", C_GND)

    proj.connect(esp, "GPIO14", r_buz, "pin 0", C_SIG)
    proj.connect(r_buz, "pin 1", q1, "B", C_SIG)
    proj.connect(buz, "neg", q1, "C", C_SIG)
    proj.connect(q1, "E", esp, "GND", C_GND)

    # Shunt & Load branches
    proj.connect(ps12, "V+", ina1, "VIN+", C_LOAD)
    proj.connect(ina1, "VIN-", rel, "COM1", C_LOAD)
    proj.connect(rel, "NO1", fan, "V+", C_LOAD)

    proj.connect(ps12, "V+", ina2, "VIN+", C_LOAD)
    proj.connect(ina2, "VIN-", rel, "COM2", C_LOAD)
    proj.connect(ina2, "VIN-", rel, "COM3", C_LOAD)
    proj.connect(rel, "NO2", lamp1, "V+", C_LOAD)
    proj.connect(rel, "NO3", lamp2, "V+", C_LOAD)

    for ld in (fan, lamp1, lamp2):
        proj.connect(ld, "V-", ps12, "V-", C_GND)
    proj.connect(rel, "GND", esp, "GND", C_GND)

    out_path = os.path.join(OUT_ROOT, "Task_10_Smart_Energy_Management.fzz")
    proj.save_fzz(out_path)
    return out_path, len(proj.parts), len(proj.wires)


BUILDERS = {
    1: build_task_01,
    2: build_task_02,
    3: build_task_03,
    4: build_task_04,
    5: build_task_05,
    6: build_task_06,
    7: build_task_07,
    8: build_task_08,
    9: build_task_09,
    10: build_task_10,
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", type=int, help="Build specific task (1-10)")
    parser.add_argument("--all", action="store_true", help="Build all 10 tasks")
    args = parser.parse_args()
    targets = sorted(BUILDERS.keys()) if args.all else [args.task or 1]
    for t in targets:
        path, np, nw = BUILDERS[t]()
        print(f"Task {t:02d}: {os.path.basename(path)} ({np} parts, {nw} wires)")
