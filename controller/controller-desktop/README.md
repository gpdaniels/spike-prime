# Desktop Controller

A Linux command-line utility written in C++ that connects to a LEGO SPIKE Prime hub over Bluetooth Classic (RFCOMM/SPP) and logs incoming serial data without requiring the official LEGO apps.

## Prerequisites

Install CMake, a C++17 compiler, and the Linux BlueZ Bluetooth development headers:

```bash
sudo apt-get update
sudo apt-get install -y build-essential cmake libbluetooth-dev bluez
```

## Building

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

## Usage

Pass your hub's Bluetooth MAC address as an argument to `controller-desktop`:

```bash
./controller-desktop 38:0B:3C:XX:XX:XX
```

Once connected, any serial output or JSON telemetry sent by the hub will print directly to your terminal. Press `Ctrl+C` to disconnect and exit.
