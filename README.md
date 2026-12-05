# LEGO SPIKE Prime Desktop Controller & Simulator

Local tools and enhancements for interacting with and simulating a LEGO SPIKE Prime hub on Linux without requiring the official LEGO applications.

---

## 1. Linux Desktop Bluetooth Controller (`controller/controller-desktop`)

A C++17 command-line client using Linux BlueZ (`libbluetooth-dev`) that connects to a SPIKE Prime hub over Bluetooth Classic (RFCOMM/SPP channel 1) and streams incoming serial data to the terminal.

### Prerequisites
```bash
sudo apt-get update
sudo apt-get install -y build-essential cmake libbluetooth-dev bluez
```

### Build Instructions
```bash
cd ~/Documents/spike-prime/controller/controller-desktop
mkdir -p BUILD
cd BUILD
cmake -DCMAKE_BUILD_TYPE=Debug ..
cmake --build .
```

### Pairing & Running
1. Turn on your SPIKE Prime hub and press the **Bluetooth button** (top-left) until it flashes blue.
2. Pair and trust the hub via `bluetoothctl`:
   ```bash
   bluetoothctl
   # Inside bluetoothctl:
   scan on
   pair <HUB_MAC_ADDRESS>
   trust <HUB_MAC_ADDRESS>
   scan off
   exit
   ```
3. Run the controller with your hub's MAC address:
   ```bash
   ./controller-desktop <HUB_MAC_ADDRESS>
   ```

---

## 2. Enhanced SPIKE Prime Hardware Simulator (`simulator`)

A `tkinter`-based desktop hardware simulator (`simulator.py`) that mimics the physical SPIKE Prime hub (5x5 LED matrix, buttons, IMU/temperature sliders, and ports `A`–`F`) so MicroPython scripts can be tested locally without physical hardware.

### Prerequisites
```bash
sudo apt-get install -y python3-tk python3-mss
```

### Custom Features Added
* **Multi-Device Port Selector (`A`–`F`):** Clicking any port button opens a popup menu to attach or disconnect:
  * **Large Motor** (`Angle 0–360°` with live axle rotation)
  * **Medium Motor** (`Angle 0–360°`)
  * **Color Sensor** (`Color ID 0–10`)
  * **Distance Sensor** (`Distance 0–200 cm`)
  * **Force Sensor** (`Force 0–10 N`)
* **Simulated `hub.port` API (`api/spike/hub.py`):**
  * Read attached sensor or motor values via `hub.port.<A-F>.device.get()[0]`
  * Control attached motor positions via `hub.port.<A-F>.motor.run_to_position(degrees)`
* **Non-Blocking Event Loop (`api/spike/utime.py`):** `utime.sleep()` pumps the `tkinter` GUI and accessory windows in 10 ms slices so CLI-launched scripts remain responsive without freezing.
* **Center Button Start/Stop Toggle (`simulator.py`):**
  * Pressing the hub's **center button** while a script is running raises `ScriptStopped` to halt execution cleanly.
  * Pressing the **center button** again restarts the last loaded script.
  * Closing the window (`X`) aborts any active script cleanly without needing `Ctrl+C`.

### Running the Simulator
Run from inside the `simulator/` directory so relative image and sound assets load properly:

```bash
cd ~/Documents/spike-prime/simulator

# Launch empty GUI (load scripts via the top menu)
python3 simulator.py

# Or launch directly with a script
python3 simulator.py scripts/test_ports.py
```

### Example Script (`scripts/test_ports.py`)
```python
import hub
import utime

while True:
    color_val = hub.port.A.device.get()[0]
    if color_val is not None:
        hub.led(color_val)
        hub.port.B.motor.run_to_position(color_val * 36)
    utime.sleep(0.1)
```

---

## Backup Files
Original files modified during setup were backed up alongside their targets:
* `simulator/simulator.py.bak`
* `simulator/api/spike/hub.py.bak`
* `simulator/api/spike/utime.py.bak`
