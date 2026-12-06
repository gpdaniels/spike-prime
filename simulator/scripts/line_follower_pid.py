import hub
from hub import display, Image
import utime

# ==========================================
# Hardware Port Configuration
# ==========================================
LEFT_SENSOR = hub.port.A.device
RIGHT_SENSOR = hub.port.B.device
LEFT_MOTOR = hub.port.C.motor
RIGHT_MOTOR = hub.port.D.motor

# ==========================================
# PID & Line-Following Tuning Constants
# ==========================================
BASE_SPEED = 45          # Forward speed (0 to 100)
KP = 0.65                # Proportional gain (responsiveness to curves)
KI = 0.005               # Integral gain (corrects steady drift)
KD = 1.20                # Derivative gain (dampens oscillation/wobble)

WHITE_THRESHOLD = 75     # Reflected light % above which surface is pure white
STEER_DEADBAND = 10      # Correction threshold before showing left/right arrow
MAX_CORRECTION = 55      # Clamp steering adjustment to prevent wheel lockup

# Put real SPIKE Prime Color Sensors into Mode 1 (Reflected Light Intensity 0-100%)
if hasattr(LEFT_SENSOR, "mode"):
    LEFT_SENSOR.mode(1)
if hasattr(RIGHT_SENSOR, "mode"):
    RIGHT_SENSOR.mode(1)

def get_reflection(sensor):
    """Returns reflected light intensity (0 = black, 100 = white)."""
    data = sensor.get()
    if data is None or data[0] is None:
        return 50
    val = data[0]
    return val[0] if isinstance(val, (tuple, list)) else val

def set_motor_speeds(left_speed, right_speed):
    """Drives left and right motors continuously."""
    left_speed = max(-100, min(100, int(left_speed)))
    right_speed = max(-100, min(100, int(right_speed)))

    # Real SPIKE Prime hardware
    if hasattr(LEFT_MOTOR, "run_at_speed"):
        LEFT_MOTOR.run_at_speed(-left_speed)
        RIGHT_MOTOR.run_at_speed(right_speed)
    # Simulator visualization fallback
    elif hasattr(LEFT_MOTOR, "run_to_position"):
        LEFT_MOTOR.run_to_position(abs(left_speed) * 3.6)
        RIGHT_MOTOR.run_to_position(abs(right_speed) * 3.6)

def update_indicator(state, current_state):
    """Only redraws the 5x5 LED matrix when the robot's steering state changes."""
    if state == current_state:
        return current_state

    if state == "GAP":
        hub.led(7)  # Yellow center button
        display.show(Image.DIAMOND)
    elif state == "LEFT":
        hub.led(6)  # Green center button
        display.show(Image.GO_LEFT)
    elif state == "RIGHT":
        hub.led(6)
        display.show(Image.GO_RIGHT)
    else:  # "STRAIGHT"
        hub.led(6)
        display.show(Image.GO_UP)

    return state

def main():
    integral = 0.0
    last_error = 0.0
    last_time = utime.ticks_ms() if hasattr(utime, "ticks_ms") else 0
    current_state = None

    print("Starting 2-Sensor PID Line Follower with Display Indicators...")
    display.clear()

    while True:
        left_val = get_reflection(LEFT_SENSOR)
        right_val = get_reflection(RIGHT_SENSOR)

        # Both sensors see white -> drive straight across broken/dashed line gap
        if left_val > WHITE_THRESHOLD and right_val > WHITE_THRESHOLD:
            integral = 0.0
            last_error = 0.0
            correction = 0.0
            current_state = update_indicator("GAP", current_state)
        else:
            error = left_val - right_val

            if hasattr(utime, "ticks_ms"):
                now = utime.ticks_ms()
                dt = max(1, utime.ticks_diff(now, last_time)) / 1000.0
                last_time = now
            else:
                dt = 0.02

            integral += error * dt
            integral = max(-500.0, min(500.0, integral))
            derivative = (error - last_error) / dt

            correction = (KP * error) + (KI * integral) + (KD * derivative)
            correction = max(-MAX_CORRECTION, min(MAX_CORRECTION, correction))
            last_error = error

            if correction < -STEER_DEADBAND:
                current_state = update_indicator("LEFT", current_state)
            elif correction > STEER_DEADBAND:
                current_state = update_indicator("RIGHT", current_state)
            else:
                current_state = update_indicator("STRAIGHT", current_state)

        set_motor_speeds(BASE_SPEED + correction, BASE_SPEED - correction)
        utime.sleep(0.02)

if __name__ == "__main__":
    main()
