# Open Questions & Unresolved Source Items

Per the project rules, no GPIO pins were invented where the supplied Arduino sketches did not assign them, and all hardware caveats from the source PDFs/sketches are preserved below.

1. **Task 1 (`Task_01.ino`) — Unassigned LEDs**:
   - The Circuit Tasks PDF lists `LED × 2`, but `Task_01.ino` does not assign any GPIO pins to discrete LEDs (and the Wiring Guide explicitly instructs leaving them unconnected unless pins are added to the sketch). They are omitted from the wired netlist.
2. **Task 2 (`Task_02.ino`) — Unassigned Red/Green LEDs**:
   - The Circuit Tasks PDF lists `Red and green LEDs` + `220 ohm resistors`, but `Task_02.ino` does not assign GPIO pins to them. They are omitted from the wired netlist.
3. **Task 4 (`Task_04.ino`) — D0/D1 USB Serial Conflict & Shared D1 Signal**:
   - `RED_LED` uses `D0` and `GREEN_LED` + `BUZZER_PIN` share `D1` (transistor-driven active buzzer). Per the sketch and Wiring Guide, D0/D1 peripherals must be disconnected while uploading via USB, and the green LED and buzzer activate together.
4. **Task 5 (`Task_05.ino`) — L298N Current Limit**:
   - Four DC geared motors are wired in parallel pairs (`OUT1/OUT2` left, `OUT3/OUT4` right). Combined motor stall current may exceed an L298N module's rating (~2A/channel); verify motor stall current and driver heatsinking before running under load.
5. **Task 7 (`Task_07.ino`) — Unassigned LEDs & MQ Sensor Warm-Up**:
   - The Circuit Tasks PDF lists `LEDs and resistors`, but `Task_07.ino` does not assign GPIOs to them. MQ-2 and MQ-7 analog outputs are protected via 10k/20k voltage dividers so ESP32 ADC pins never exceed 3.3V.
6. **Task 8 (`Task_08.ino`) — Unused MPU6050 & SIM800L 2G Dependency**:
   - `MPU6050` is wired on the shared I2C bus (`D20/D21`) per the Wiring Guide, though `Task_08.ino` does not read MPU6050 data. SIM800L requires a ~4.0V, ~2A burst supply (modeled via LM2596 + 1000uF/100nF decoupling) and local 2G network availability.
7. **Task 9 (`Transmitter.ino` / `Receiver.ino`) — Folder Naming & CAN Oscillator**:
   - The receiver sketch is located at `source_code/Task_10/Receiver.ino` in the supplied archive; both sketches are bundled into `Task_09_CAN_Bus_Monitoring.fzz` as `Transmitter.ino` and `Receiver.ino`. Both MCP2515 modules must match `MCP_8MHZ` and `500 kbps`.
8. **Task 10 (`Task_11.ino`) — Folder Naming & I2C Addresses**:
   - The energy-monitoring sketch is located at `source_code/Task_11/Task_11.ino` in the supplied archive and bundled into `Task_10_Smart_Energy_Management.fzz`. The two INA219 modules must have distinct I2C addresses (`0x40` and `0x41`).
