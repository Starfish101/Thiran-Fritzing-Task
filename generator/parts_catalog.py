from part_library import load_core_part, load_fzpz_part, create_custom_module_part

_CACHE = {}

def get_part(key):
    if key in _CACHE:
        return _CACHE[key]
    p = _build_part(key)
    _CACHE[key] = p
    return p

def _build_part(key):
    # --- Core Fritzing Parts ---
    if key == "uno":
        return load_core_part("core/arduino_Uno_Rev3(fix).fzp")
    if key == "mega":
        return load_core_part("core/Arduino_MEGA_2560-Rev3(fix).fzp")
    if key in ("resistor_10k", "resistor_4k7", "resistor_220", "resistor_1k", "resistor_2k", "resistor_20k", "resistor_120"):
        return load_core_part("core/resistor.fzp")
    if key == "ldr":
        return load_core_part("core/LDR_photocell_300mil.fzp")
    if key == "dc_motor":
        return load_core_part("obsolete/dc_motor.fzp")
    if key == "hcsr04":
        return load_core_part("core/HC-SR04 Ultrasonic Distance Sensor.fzp")
    if key == "servo":
        return create_custom_module_part(
            "custom_sg90_servo", "SG90 9g Micro Servo", "SG90 Servo",
            left_pins=["Vcc", "pulse", "gnd"],
            body_color="#1e4e79", accent_color="#3498db", width_in=1.05, height_in=0.75, notes="5V Ext Supply",
        )
    if key == "mpu6050":
        return load_core_part("core/InvenSense_MPU6050.fzp")
    if key == "hc05":
        return create_custom_module_part(
            "custom_hc05_bluetooth", "HC-05 Bluetooth Module", "HC-05 BT",
            left_pins=["VCC", "GND", "TXD", "RXD"],
            body_color="#1b4f72", accent_color="#2980b9", width_in=1.15, height_in=0.9, notes="3.3V RXD",
        )
    if key == "llc":
        return load_core_part("core/Level-Converter-v11.fzp")
    if key == "buzzer":
        return create_custom_module_part(
            "custom_buzzer", "Active Buzzer Module", "Buzzer",
            left_pins=["pos", "neg"],
            body_color="#1c1c1c", accent_color="#444444", width_in=0.85, height_in=0.65, notes="Active 5V",
        )
    if key == "led_5mm":
        return load_core_part("core/LED-generic-5mm.fzp")
    if key == "npn":
        return load_core_part("core/sparkfun-discretesemi-transistor_npn-to92.fzp")
    if key == "diode_1n4001":
        return load_core_part("core/diode_1N4001_300mil.fzp")
    if key == "pushbutton":
        return load_core_part("core/pushbutton_4_horizontal.fzp")
    if key == "potentiometer":
        return create_custom_module_part(
            "custom_potentiometer", "10k Potentiometer", "10k Pot",
            bottom_pins=["leg1", "wiper", "leg2"],
            body_color="#1b4f72", accent_color="#2e86c1", width_in=0.95, height_in=0.75, notes="Analog A0",
        )
    if key == "cap_electrolytic":
        return load_core_part("core/capacitor_electrolytic_medium.fzp")
    if key == "cap_ceramic":
        return load_core_part("core/capacitor_ceramic_100mil.fzp")
    if key == "lm2596":
        return create_custom_module_part(
            "custom_lm2596", "LM2596 Buck Converter", "LM2596 Buck",
            left_pins=["IN+", "IN-"], right_pins=["OUT+", "OUT-"],
            body_color="#154360", accent_color="#2471a3", width_in=1.25, height_in=0.85, notes="Step-Down",
        )

    # --- Bundled .fzpz Parts (verified rendering) ---
    if key == "lcd_i2c":
        return load_fzpz_part("LCD1602-I2C.fzpz")
    if key == "mq2":
        return load_fzpz_part("MQ-2 Gas Sensor.fzpz")
    if key == "flame":
        return load_fzpz_part("Flame Sensor Module.fzpz")
    if key == "solar_panel":
        return load_fzpz_part("Solar Panel.fzpz")
    if key == "water_pump":
        return load_fzpz_part("WATER PUMP.fzpz")
    if key == "rain_sensor":
        return load_fzpz_part("YL-83_Rain_Sensor_-_Control_Board.fzpz")

    # --- Custom Fritzing Parts (documented approximate representations) ---
    if key == "esp32_devkit_v1":
        return create_custom_module_part(
            "custom_esp32_devkit_v1", "ESP32 DevKit V1 (30-pin)", "ESP32 DevKit V1",
            left_pins=["3V3", "EN", "VP/36", "VN/39", "GPIO34", "GPIO35", "GPIO32", "GPIO33", "GPIO25", "GPIO26", "GPIO27", "GPIO14", "GPIO12", "GND", "GPIO13"],
            right_pins=["VIN", "GND", "GPIO23", "GPIO22", "TX0", "RX0", "GPIO21", "GPIO19", "GPIO18", "GPIO5", "GPIO17", "GPIO16", "GPIO4", "GPIO2", "GPIO15"],
            body_color="#1e242b", accent_color="#384452", width_in=1.55, height_in=2.15, notes="30-Pin 3.3V Logic",
        )
    if key == "dht22":
        return create_custom_module_part(
            "custom_dht22", "DHT22 Temp/Humidity Sensor", "DHT22",
            left_pins=["VCC", "DATA", "NC", "GND"],
            body_color="#d8e4ef", accent_color="#8ab4d8", width_in=1.0, height_in=0.9, notes="3.3V-5V",
        )
    if key == "pir_hcsr501":
        return create_custom_module_part(
            "custom_pir_hcsr501", "HC-SR501 PIR Motion Sensor", "PIR HC-SR501",
            right_pins=["VCC", "OUT", "GND"],
            body_color="#1e6b3a", accent_color="#4caf50", width_in=1.15, height_in=0.95, notes="3.3V OUT",
        )
    if key == "relay_4ch":
        return create_custom_module_part(
            "custom_relay_4ch", "4-Channel Relay Module", "4-Ch Relay",
            left_pins=["VCC", "GND", "IN1", "IN2", "IN3", "IN4"],
            right_pins=["COM1", "NO1", "COM2", "NO2", "COM3", "NO3", "COM4", "NO4"],
            body_color="#174a7e", accent_color="#2a72b5", width_in=1.65, height_in=1.35, notes="Active-LOW",
        )
    if key == "relay_1ch":
        return create_custom_module_part(
            "custom_relay_1ch", "1-Channel Relay Module", "1-Ch Relay",
            left_pins=["VCC", "GND", "IN"],
            right_pins=["COM", "NO", "NC"],
            body_color="#174a7e", accent_color="#2a72b5", width_in=1.25, height_in=0.85, notes="Active-LOW",
        )
    if key == "dc_supply_5v":
        return create_custom_module_part(
            "custom_dc_supply_5v", "5V Regulated DC Supply", "5V DC Supply",
            right_pins=["V+", "V-"],
            body_color="#4a1c1c", accent_color="#8a3333", width_in=1.15, height_in=0.7, notes="Regulated 5V",
        )
    if key == "dc_supply_12v":
        return create_custom_module_part(
            "custom_dc_supply_12v", "12V DC Power Supply", "12V DC Supply",
            right_pins=["V+", "V-"],
            body_color="#4a1c1c", accent_color="#8a3333", width_in=1.15, height_in=0.7, notes="12V DC",
        )
    if key == "dc_supply_load":
        return create_custom_module_part(
            "custom_dc_supply_load", "DC Load Power Supply", "DC Load Supply",
            right_pins=["V+", "V-"],
            body_color="#4a2c10", accent_color="#8a5420", width_in=1.2, height_in=0.7, notes="Low-V DC",
        )
    if key == "dc_fan":
        return create_custom_module_part(
            "custom_dc_fan", "DC Cooling/Exhaust Fan", "DC Fan",
            left_pins=["V+", "V-"],
            body_color="#2c2c2c", accent_color="#555555", width_in=1.05, height_in=0.8, notes="Low-V DC",
        )
    if key == "dc_lamp":
        return create_custom_module_part(
            "custom_dc_lamp", "DC Lamp Load", "DC Lamp",
            left_pins=["V+", "V-"],
            body_color="#5c4b12", accent_color="#a88b22", width_in=1.05, height_in=0.8, notes="Low-V DC",
        )
    if key == "ir_sensor":
        return create_custom_module_part(
            "custom_ir_sensor", "IR Obstacle Sensor Module", "IR Sensor",
            left_pins=["VCC", "GND", "OUT"],
            body_color="#1b3b6f", accent_color="#2c5aa0", width_in=1.05, height_in=0.75, notes="Active-LOW",
        )
    if key == "soil_moisture":
        return create_custom_module_part(
            "custom_soil_moisture", "Capacitive Soil Moisture Sensor", "Soil Moisture",
            right_pins=["VCC", "GND", "AO"],
            body_color="#263238", accent_color="#455a64", width_in=1.25, height_in=0.8, notes="3.3V-5V",
        )
    if key == "ph_sensor":
        return create_custom_module_part(
            "custom_ph_sensor", "pH Sensor Module", "pH Sensor",
            right_pins=["VCC", "GND", "AO"],
            body_color="#1b4d3e", accent_color="#2e7d64", width_in=1.15, height_in=0.8, notes="5V (Div to 3.3V)",
        )
    if key == "oled_ssd1306":
        return create_custom_module_part(
            "custom_oled_ssd1306", "0.96in I2C OLED (SSD1306)", "OLED SSD1306",
            left_pins=["VCC", "GND", "SCL", "SDA"],
            body_color="#102030", accent_color="#00bcd4", width_in=1.25, height_in=0.95, notes="I2C 0x3C",
        )
    if key == "rfid_rc522":
        return create_custom_module_part(
            "custom_rfid_rc522", "RC522 RFID Reader (3.3V)", "RC522 RFID",
            left_pins=["3.3V", "RST", "GND", "IRQ", "MISO", "MOSI", "SCK", "SDA"],
            body_color="#154360", accent_color="#2980b9", width_in=1.35, height_in=1.35, notes="3.3V ONLY",
        )
    if key == "keypad_4x4":
        return create_custom_module_part(
            "custom_keypad_4x4", "4x4 Matrix Keypad", "4x4 Keypad",
            left_pins=["R1", "R2", "R3", "R4", "C1", "C2", "C3", "C4"],
            body_color="#2c2c34", accent_color="#4a4a58", width_in=1.35, height_in=1.4, notes="4x4 Matrix",
        )
    if key == "fingerprint":
        return create_custom_module_part(
            "custom_fingerprint", "Optical Fingerprint Sensor", "Fingerprint",
            left_pins=["VCC", "GND", "TX", "RX"],
            body_color="#212f3d", accent_color="#34495e", width_in=1.25, height_in=0.95, notes="UART 57600",
        )
    if key == "l298n":
        return create_custom_module_part(
            "custom_l298n", "L298N Dual H-Bridge Driver", "L298N Driver",
            left_pins=["VMS", "GND", "5V", "ENA", "IN1", "IN2", "IN3", "IN4", "ENB"],
            right_pins=["OUT1", "OUT2", "OUT3", "OUT4"],
            body_color="#7b241c", accent_color="#b03a2e", width_in=1.6, height_in=1.55, notes="2A/Ch Max",
        )
    if key == "battery_pack":
        return create_custom_module_part(
            "custom_battery_pack", "Battery Pack", "Battery Pack",
            right_pins=["+", "-"],
            body_color="#333333", accent_color="#666666", width_in=1.1, height_in=0.75, notes="DC Pack",
        )
    if key == "vreg_5v":
        return create_custom_module_part(
            "custom_vreg_5v", "5V Voltage Regulator", "5V Regulator",
            left_pins=["IN", "GND"], right_pins=["OUT"],
            body_color="#2c3e50", accent_color="#5d6d7e", width_in=1.1, height_in=0.75, notes="Reg 5V",
        )
    if key == "ina219":
        return create_custom_module_part(
            "custom_ina219", "INA219 Current/Voltage Sensor", "INA219",
            left_pins=["VCC", "GND", "SCL", "SDA"],
            right_pins=["VIN+", "VIN-"],
            body_color="#1f4e79", accent_color="#3a7ca5", width_in=1.2, height_in=0.95, notes="I2C Shunt",
        )
    if key == "solar_controller":
        return create_custom_module_part(
            "custom_solar_controller", "Solar Charge Controller", "Solar Controller",
            left_pins=["PV+", "PV-", "BAT+", "BAT-"],
            right_pins=["LOAD+", "LOAD-"],
            body_color="#145a32", accent_color="#27ae60", width_in=1.55, height_in=1.1, notes="PV/BAT/LOAD",
        )
    if key == "mq7":
        return create_custom_module_part(
            "custom_mq7", "MQ-7 CO Gas Sensor", "MQ-7 CO",
            right_pins=["VCC", "GND", "DO", "AO"],
            body_color="#4a235a", accent_color="#7d3c98", width_in=1.15, height_in=0.9, notes="5V Heater",
        )
    if key == "sw420":
        return create_custom_module_part(
            "custom_sw420", "SW-420 Vibration Sensor", "SW-420 Vib",
            right_pins=["VCC", "GND", "DO"],
            body_color="#1b4f72", accent_color="#2e86c1", width_in=1.15, height_in=0.8, notes="3.3V DO",
        )
    if key == "neo6m_gps":
        return create_custom_module_part(
            "custom_neo6m_gps", "NEO-6M GPS Module", "NEO-6M GPS",
            left_pins=["VCC", "RX", "TX", "GND"],
            body_color="#1b4f72", accent_color="#2874a6", width_in=1.25, height_in=0.9, notes="9600 Baud",
        )
    if key == "sim800l":
        return create_custom_module_part(
            "custom_sim800l", "SIM800L GSM Module", "SIM800L GSM",
            left_pins=["VCC", "RST", "RXD", "TXD", "GND"],
            body_color="#78281f", accent_color="#b03a2e", width_in=1.25, height_in=1.0, notes="4V 2A Burst",
        )
    if key == "mcp2515":
        return create_custom_module_part(
            "custom_mcp2515", "MCP2515 CAN Bus Module", "MCP2515 CAN",
            left_pins=["VCC", "GND", "CS", "MOSI", "MISO", "SCK", "INT"],
            right_pins=["CANH", "CANL"],
            body_color="#1f3a52", accent_color="#2e86c1", width_in=1.4, height_in=1.25, notes="8MHz 500kbps",
        )
    if key == "ds18b20":
        return create_custom_module_part(
            "custom_ds18b20", "DS18B20 Temperature Sensor", "DS18B20",
            right_pins=["GND", "DATA", "VDD"],
            body_color="#212f3d", accent_color="#566573", width_in=1.05, height_in=0.75, notes="1-Wire",
        )
    if key == "hall_sensor":
        return create_custom_module_part(
            "custom_hall_sensor", "Hall Effect Sensor Module", "Hall Sensor",
            right_pins=["VCC", "GND", "OUT"],
            body_color="#2c3e50", accent_color="#5499c7", width_in=1.1, height_in=0.75, notes="Interrupt D2",
        )
    if key == "ds3231":
        return create_custom_module_part(
            "custom_ds3231", "DS3231 I2C RTC Module", "DS3231 RTC",
            left_pins=["VCC", "GND", "SCL", "SDA"],
            body_color="#154360", accent_color="#2471a3", width_in=1.2, height_in=0.9, notes="I2C 0x68",
        )
    if key == "microsd":
        return create_custom_module_part(
            "custom_microsd", "MicroSD Card Module", "MicroSD",
            left_pins=["VCC", "GND", "CS", "MOSI", "MISO", "SCK"],
            body_color="#1b4f72", accent_color="#2980b9", width_in=1.25, height_in=1.15, notes="SPI 3.3V",
        )
    if key == "fuse":
        return create_custom_module_part(
            "custom_fuse", "Inline Fuse", "Fuse",
            left_pins=["pin0"], right_pins=["pin1"],
            body_color="#5b2c6f", accent_color="#8e44ad", width_in=0.85, height_in=0.5, notes="Protection",
        )
    raise KeyError(f"Unknown part key: {key}")
