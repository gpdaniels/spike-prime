import hub
import utime

print("Starting custom simulator script! Move the Pitch or Temperature sliders...")

while True:
    yaw, pitch, roll = hub.motion.yaw_pitch_roll()
    temp = hub.temperature()

    if pitch > 30:
        hub.led(9)      # Red when tilted forward
    elif pitch < -30:
        hub.led(3)      # Blue when tilted backward
    elif temp > 35:
        hub.led(7)      # Yellow/Orange when hot
    else:
        hub.led(6)      # Green when level and cool

    print(f"Yaw: {yaw}, Pitch: {pitch}, Temp: {temp}")
    utime.sleep(0.2)
