# Validation Report

**Fritzing Version Used:** Fritzing 0.9.4b (`fritzing-3d61c58421bdb63ca903bb5d11310a257f1ec0ed-develop-548.64.pc\Fritzing.exe`)  
**Validation Method:**
1. Deterministic ZIP archive & `.fz` XML structural verification (confirming every `WireModuleID` has valid `connector0` and `connector1` endpoints attached to existing component `modelIndex` and `connectorId` targets).
2. Headless Fritzing CLI load & SVG export (`Fritzing.exe -svg`) across all 10 `.fzz` projects, verifying exit code `0` and non-empty Breadboard SVG output.
3. Visual inspection of Task 1 Breadboard SVG rendered to PNG via headless Edge. (Interactive GUI click-testing was not used; CLI `Fritzing.exe -svg` exercises the full Fritzing project loader and renderer.)

## Per-Project Results

| Project | Parts | Wires | Broken Links | Fritzing `-svg` Exit | Breadboard SVG Size | Status |
|---|---:|---:|---:|---:|---:|---|
| `Task_01_Smart_Home_Automation.fzz` | 11 | 26 | 0 | 0 | 47,489 B | PASS |
| `Task_02_Automatic_Vehicle_Parking.fzz` | 11 | 31 | 0 | 0 | 436,355 B | PASS |
| `Task_03_Smart_Agriculture.fzz` | 14 | 31 | 0 | 0 | 53,645 B | PASS |
| `Task_04_RFID_Door_Security.fzz` | 15 | 45 | 0 | 0 | 355,007 B | PASS |
| `Task_05_Obstacle_Avoiding_Robot.fzz` | 18 | 52 | 0 | 0 | 620,857 B | PASS |
| `Task_06_Solar_Tracking.fzz` | 19 | 39 | 0 | 0 | 372,269 B | PASS |
| `Task_07_Industrial_Safety.fzz` | 19 | 40 | 0 | 0 | 64,792 B | PASS |
| `Task_08_GPS_GSM_Tracking.fzz` | 14 | 35 | 0 | 0 | 285,314 B | PASS |
| `Task_09_CAN_Bus_Monitoring.fzz` | 18 | 46 | 0 | 0 | 586,679 B | PASS |
| `Task_10_Smart_Energy_Management.fzz` | 18 | 54 | 0 | 0 | 72,913 B | PASS |

## Limitations & Notes

- **Breadboard View Only:** Only Breadboard view connections are generated; schematic and PCB views do not contain routed traces/wires.
- **Custom Part Footprints:** Custom `.fzp` parts in `custom_parts/` use 0.1-inch header spacing for breadboard/schematic readability and are not verified physical PCB footprints.
- **Source Caveats:** See `open_questions.md` for unassigned LEDs (Tasks 1, 2, 7), D0/D1 USB serial sharing (Task 4), L298N current limits (Task 5), unused MPU6050 / 2G dependency (Task 8), and source folder naming (Tasks 9, 10).
