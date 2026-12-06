# Desktop Controller & Simulator Setup

A Linux command-line utility written in C++ that connects to a LEGO SPIKE Prime hub over Bluetooth Classic (RFCOMM/SPP) and logs incoming serial data without requiring the official LEGO apps, alongside enhancements to the `tkinter` hardware simulator (`../../simulator`).

## Prerequisites

Install CMake, a C++17 compiler, and the Linux BlueZ Bluetooth development headers:

```bash
sudo apt-get update
sudo apt-get install -y build-essential cmake libbluetooth-dev bluez
```

For the simulator GUI and screenshot support:

```bash
sudo apt-get install -y python3-tk python3-mss
```

## Building the Desktop Controller

From the `controller-desktop` directory, create a `BUILD` folder and compile with CMake:

```bash
mkdir -p BUILD
cd BUILD
cmake -DCMAKE_BUILD_TYPE=Debug ..
cmake --build .
```

This produces the `controller-desktop` executable inside `BUILD/`.

## Pairing the SPIKE Prime Hub

1. Turn on your SPIKE Prime hub and press the **Bluetooth button** (top-left) until it flashes blue.
2. Open `bluetoothctl` in your terminal:
   ```bash
   bluetoothctl
   ```
3. Scan for the hub (usually named `LEGO Hub` or `LEGO Technic Large Hub`), then pair and trust it using its MAC address:
   ```text
   scan on
   pair 38:0B:3C:XX:XX:XX
   trust 38:0B:3C:XX:XX:XX
   scan off
   exit
   ```

*(Tip: You can list already-paired devices at any time with `bluetoothctl devices`.)*

## Running the Desktop Controller

Pass your hub's Bluetooth MAC address as an argument to `controller-desktop`:

```bash
./controller-desktop 38:0B:3C:XX:XX:XX
```

Once connected, any serial output or JSON telemetry sent by the hub will print directly to your terminal. Press `Ctrl+C` to disconnect and exit.

---

## Enhanced Hardware Simulator (`../../simulator`)

If you do not have a physical hub connected, you can test MicroPython scripts locally using `simulator.py`:

* **Multi-Device Port Selector (`A`–`F`):** Clicking any port opens a popup menu to attach or disconnect a **Large Motor**, **Medium Motor**, **Color Sensor**, **Distance Sensor**, or **Force Sensor**.
* **Simulated `hub.port` API (`api/spike/hub.py`):** Read attached sensor or motor values via `hub.port.<A-F>.device.get()` and move motors via `hub.port.<A-F>.motor.run_to_position(degrees)`.
* **Non-Blocking Event Loop (`api/spike/utime.py`):** `utime.sleep()` pumps the `tkinter` GUI and accessory windows in 10 ms slices so CLI-launched scripts remain responsive.
* **Center Button Start/Stop Toggle (`simulator.py`):** Pressing the hub's center button stops an active script cleanly and restarts the last loaded script when pressed again.

* **Dual-Mode Color Sensor (`simulator.py` & `api/spike/hub.py`):** Toggle between Color ID (`0–10` with color names) and Reflected Light (`0–100%`) via GUI radio buttons or `hub.port.<A-F>.device.mode(0|1)`.
* **5x5 LED Matrix (`hub.display` & `hub.Image`):** Full support for `display.show()`, `display.pixel()`, `display.clear()`, `display.rotation()`, built-in icons (`Image.HAPPY`, `Image.GO_UP`, `Image.DIAMOND`, etc.), animations, and scrolling 5x5 bitmap text.
* **Sample Scripts:** Includes `scripts/test_ports.py` and `scripts/line_follower_pid.py` (a 2-sensor PID line follower with broken-line gap crossing and live 5x5 matrix steering indicators).

### Running the Simulator

```bash
cd ~/Documents/spike-prime/simulator
python3 simulator.py scripts/test_ports.py
```
