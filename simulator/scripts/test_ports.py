import hub
import utime

print("Click Port A to attach a Color Sensor, and Port B to attach a Motor!")

while True:
    color_val = hub.port.A.device.get()[0]
    if color_val is not None:
        hub.led(color_val)               # Match hub LED to Color Sensor slider
        hub.port.B.motor.run_to_position(color_val * 36)  # Rotate motor on Port B

    print("Port A:", hub.port.A.device.get(), "| Port B:", hub.port.B.device.get())
    utime.sleep(0.2)
