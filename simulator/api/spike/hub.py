import simulator_gui

# 'hub': {
#   'display': 'Display',
#   'config': 'dict',
#   'repl_restart': 'function',
#   'BT_VCP': 'type',
#   'bluetooth': 'bluetooth',
#   'TOP': 'int',
#   '__class__': 'type',
#   'sound': 'Sound',
#   'temperature': 'function',
#   'status': 'function',
#   'battery': 'Battery',
#   '__version__': 'str',
#   'motion': 'Motion',
#   'LEFT': 'int',
#   'supervision': 'supervision',
#   'USB_VCP': 'type',
#   '__name__': 'str',
#   'BACK': 'int',
#   'led': 'function',
#   'BOTTOM': 'int',
#   'reset': 'function',
#   'powerdown_timeout': 'function',
#   'Image': 'type',
#   'RIGHT': 'int',
#   'button': 'type',
#   'file_transfer': 'function',
#   'info': 'function',
#   'power_off': 'function',
#   'FRONT': 'int',
#   'port': 'type'
# }

def repl_restart():
    pass


def temperature():
    return simulator_gui.get_temperature()


def status():
    pass


def led(*arguments):
    if (len(arguments) == 0):
        # Get current colour.
        return simulator_gui.get_led()
    if (len(arguments) == 1):
        # Set from colour list.
        if (arguments[0] == 0): simulator_gui.set_led(0, 0, 0)
        elif (arguments[0] == 1): simulator_gui.set_led(255, 7, 20)
        elif (arguments[0] == 2): simulator_gui.set_led(255, 10, 100)
        elif (arguments[0] == 3): simulator_gui.set_led(0, 0, 80)
        elif (arguments[0] == 4): simulator_gui.set_led(0, 57, 57)
        elif (arguments[0] == 5): simulator_gui.set_led(0, 112, 28)
        elif (arguments[0] == 6): simulator_gui.set_led(0, 80, 0)
        elif (arguments[0] == 7): simulator_gui.set_led(255, 35, 0)
        elif (arguments[0] == 8): simulator_gui.set_led(255, 15, 0)
        elif (arguments[0] == 9): simulator_gui.set_led(255, 0, 0)
        elif (arguments[0] == 10): simulator_gui.set_led(255, 70, 35)
        else: simulator_gui.set_led(102, 28, 14)
    if (len(arguments) == 3):
        # Set from RGB
        simulator_gui.set_led(arguments[0], arguments[1], arguments[2])


def reset():
    pass


def powerdown_timeout():
    pass


class Motion():
    def yaw_pitch_roll(self):
        return simulator_gui.get_yaw_pitch_roll()

    def accelerometer(self):
        pass

    def gyroscope(self):
        pass

    def orientation(self):
        pass

    def gesture(self):
        pass


motion = Motion()


class _SimulatedDevice:
    def __init__(self, port_name):
        self._port = port_name

    def _widget(self):
        return simulator_gui.ports.get(self._port)

    def mode(self, mode_id):
        w = self._widget()
        if w and hasattr(w, "set_mode"):
            w.set_mode(mode_id)

    def get(self):
        widget = self._widget()
        if widget is None:
            return [None]
        if hasattr(widget, "value"):
            return [widget.value.get()]
        if hasattr(widget, "angle"):
            return [widget.angle.get()]
        return [None]


class _SimulatedMotor:
    def __init__(self, port_name):
        self._port = port_name

    def _widget(self):
        return simulator_gui.ports.get(self._port)

    def run_to_position(self, degrees, speed=50):
        widget = self._widget()
        if widget is None:
            return
        degrees = int(degrees) % 360
        if hasattr(widget, "angle"):
            widget.angle.set(degrees)
        elif hasattr(widget, "value"):
            widget.value.set(degrees)


class _SimulatedPort:
    def __init__(self, port_name):
        self.device = _SimulatedDevice(port_name)
        self.motor = _SimulatedMotor(port_name)


class Port:
    A = _SimulatedPort("A")
    B = _SimulatedPort("B")
    C = _SimulatedPort("C")
    D = _SimulatedPort("D")
    E = _SimulatedPort("E")
    F = _SimulatedPort("F")


port = Port()


class Image:
    def __init__(self, data="00000:00000:00000:00000:00000"):
        if isinstance(data, Image):
            self._str = data._str
        else:
            self._str = str(data)

    def __str__(self):
        return self._str

    def __getitem__(self, item):
        return self._str[item]

    def width(self):
        return 5

    def height(self):
        return 5

    def get_pixel(self, x, y):
        rows = self._str.split(":")
        return int(rows[y][x])

    def set_pixel(self, x, y, value):
        rows = [list(r) for r in self._str.split(":")]
        rows[y][x] = str(max(0, min(9, int(value))))
        self._str = ":".join("".join(r) for r in rows)


_BUILTINS = {
    "HAPPY": "00000:09090:00000:90009:09990",
    "SMILE": "00000:00000:00000:90009:09990",
    "SAD": "00000:09090:00000:09990:90009",
    "CONFUSED": "00000:09090:00000:09090:90909",
    "ANGRY": "90009:09090:00000:99999:90909",
    "ASLEEP": "00000:99099:00000:09990:00000",
    "SURPRISED": "09090:00000:00900:09090:00900",
    "SILLY": "90009:00000:99999:00909:00999",
    "FABULOUS": "99999:99099:00000:09990:00000",
    "MEH": "09090:00000:00090:00900:09000",
    "YES": "00000:00009:00090:90900:09000",
    "NO": "90009:09090:00900:09090:90009",
    "HEART": "09090:99999:99999:09990:00900",
    "HEART_SMALL": "00000:09090:09990:00900:00000",
    "GO_UP": "00900:09990:90909:00900:00900",
    "GO_DOWN": "00900:00900:90909:09990:00900",
    "GO_LEFT": "00900:09000:99999:09000:00900",
    "GO_RIGHT": "00900:00090:99999:00090:00900",
    "ARROW_N": "00900:09990:90909:00900:00900",
    "ARROW_NE": "00999:00099:00909:09000:90000",
    "ARROW_E": "00900:00090:99999:00090:00900",
    "ARROW_SE": "90000:09000:00909:00099:00999",
    "ARROW_S": "00900:00900:90909:09990:00900",
    "ARROW_SW": "00009:00090:90900:99000:99900",
    "ARROW_W": "00900:09000:99999:09000:00900",
    "ARROW_NW": "99900:99000:90900:00090:00009",
    "TRIANGLE": "00000:00900:09090:99999:00000",
    "TRIANGLE_LEFT": "90000:99000:90900:90090:99999",
    "CHESSBOARD": "09090:90909:09090:90909:09090",
    "DIAMOND": "00900:09090:90009:09090:00900",
    "DIAMOND_SMALL": "00000:00900:09090:00900:00000",
    "SQUARE": "99999:90009:90009:90009:99999",
    "SQUARE_SMALL": "00000:09990:09090:09990:00000",
    "RABBIT": "90900:90900:99990:99090:99990",
    "COW": "90009:90009:99999:09990:00900",
    "MUSIC_CROTCHET": "00900:00900:00900:99900:99900",
    "MUSIC_QUAVER": "00900:00990:00909:99900:99900",
    "MUSIC_QUAVERS": "09999:09009:09009:99099:99099",
    "PITCHFORK": "90909:90909:99999:00900:00900",
    "XMAS": "00900:09990:00900:09990:99999",
    "PACMAN": "09999:99090:99900:99990:09999",
    "TARGET": "00900:09990:99099:09990:00900",
    "TSHIRT": "99099:99999:09990:09990:09990",
    "ROLLERSKATE": "00099:00099:99999:99999:09090",
    "DUCK": "09900:99900:09999:09990:00000",
    "HOUSE": "00900:09990:99999:09990:09090",
    "TORTOISE": "00000:09990:99999:09090:00000",
    "BUTTERFLY": "99099:99999:00900:99999:99099",
    "STICKFIGURE": "00900:99999:00900:09090:90009",
    "GHOST": "99999:90909:99999:99999:90909",
    "SWORD": "00900:00900:00900:09990:00900",
    "GIRAFFE": "99000:09000:09000:09990:09090",
    "SKULL": "09990:90909:99999:09990:09990",
    "UMBRELLA": "09990:99999:00900:90900:09900",
    "SNAKE": "99000:99099:09090:09990:00000",
    "CLOCK1": "00090:00090:00900:00000:00000",
    "CLOCK2": "00000:00099:00900:00000:00000",
    "CLOCK3": "00000:00000:00999:00000:00000",
    "CLOCK4": "00000:00000:00900:00099:00000",
    "CLOCK5": "00000:00000:00900:00090:00090",
    "CLOCK6": "00000:00000:00900:00900:00900",
    "CLOCK7": "00000:00000:00900:09000:09000",
    "CLOCK8": "00000:00000:00900:99000:00000",
    "CLOCK9": "00000:00000:99900:00000:00000",
    "CLOCK10": "00000:99000:00900:00000:00000",
    "CLOCK11": "09000:09000:00900:00000:00000",
    "CLOCK12": "00900:00900:00900:00000:00000",
}

for _k, _v in _BUILTINS.items():
    setattr(Image, _k, Image(_v))

Image.ALL_ARROWS = [Image.ARROW_E, Image.ARROW_N, Image.ARROW_NE, Image.ARROW_NW, Image.ARROW_S, Image.ARROW_SE, Image.ARROW_SW, Image.ARROW_W]
Image.ALL_CLOCKS = [getattr(Image, f"CLOCK{i}") for i in range(1, 13)]

_FONT_5X5 = {
    " ": "00000:00000:00000:00000:00000",
    "A": "09990:90009:99999:90009:90009",
    "B": "99990:90009:99990:90009:99990",
    "C": "09999:90000:90000:90000:09999",
    "D": "99900:90090:90009:90090:99900",
    "E": "99999:90000:99990:90000:99999",
    "F": "99999:90000:99990:90000:90000",
    "G": "09999:90000:90999:90009:09990",
    "H": "90009:90009:99999:90009:90009",
    "I": "09990:00900:00900:00900:09990",
    "J": "00999:00090:00090:90090:09900",
    "K": "90090:90900:99000:90900:90090",
    "L": "90000:90000:90000:90000:99999",
    "M": "90009:99099:90909:90009:90009",
    "N": "90009:99009:90909:90099:90009",
    "O": "09990:90009:90009:90009:09990",
    "P": "99990:90009:99990:90000:90000",
    "Q": "09990:90009:90909:90090:09909",
    "R": "99990:90009:99990:90090:90009",
    "S": "09999:90000:09990:00009:99990",
    "T": "99999:00900:00900:00900:00900",
    "U": "90009:90009:90009:90009:09990",
    "V": "90009:90009:90009:09090:00900",
    "W": "90009:90009:90909:99099:90009",
    "X": "90009:09090:00900:09090:90009",
    "Y": "90009:09090:00900:00900:00900",
    "Z": "99999:00090:00900:09000:99999",
    "0": "09990:90099:90909:99009:09990",
    "1": "00900:09900:00900:00900:09990",
    "2": "09990:90009:00990:09000:99999",
    "3": "99990:00009:00990:00009:99990",
    "4": "90090:90090:99999:00090:00090",
    "5": "99999:90000:99990:00009:99990",
    "6": "09990:90000:99990:90009:09990",
    "7": "99999:00090:00900:09000:09000",
    "8": "09990:90009:09990:90009:09990",
    "9": "09990:90009:09999:00009:09990",
    "!": "00900:00900:00900:00000:00900",
    "?": "09990:90009:00990:00000:00900",
    "-": "00000:00000:09990:00000:00000",
    ":": "00000:00900:00000:00900:00000",
}


class Display:
    def __init__(self):
        self._buffer = "00000:00000:00000:00000:00000"
        self._rot = 0

    def _rotate_str(self, img_str, deg):
        rows = [list(r) for r in img_str.split(":")]
        steps = (deg // 90) % 4
        for _ in range(steps):
            rows = [list(reversed(col)) for col in zip(*rows)]
        return ":".join("".join(r) for r in rows)

    def _render(self, img_str):
        self._buffer = img_str
        rotated = self._rotate_str(img_str, self._rot)
        simulator_gui.set_image(rotated)

    def clear(self):
        self._render("00000:00000:00000:00000:00000")

    def rotation(self, degrees=None):
        if degrees is None:
            return self._rot
        self._rot = (self._rot + int(degrees)) % 360
        self._render(self._buffer)
        return self._rot

    def pixel(self, x, y, brightness=None):
        if brightness is None:
            return simulator_gui.get_pixel(x, y)
        img = Image(self._buffer)
        img.set_pixel(x, y, brightness)
        self._render(str(img))

    def show(self, image=None, delay=400, clear=False, wait=True, loop=False, fade=0, callback=None):
        import utime
        if image is None:
            return self._buffer

        if isinstance(image, Image):
            self._render(str(image))
            if clear:
                utime.sleep(delay / 1000.0)
                self.clear()
        elif isinstance(image, (list, tuple)):
            count = 1 if loop is False else (-1 if loop is True else int(loop))
            while count != 0:
                for frame in image:
                    self._render(str(frame))
                    utime.sleep(delay / 1000.0)
                if count > 0:
                    count -= 1
            if clear:
                self.clear()
        elif isinstance(image, str):
            text = image.upper()
            count = 1 if loop is False else (-1 if loop is True else int(loop))
            while count != 0:
                for ch in text:
                    glyph = _FONT_5X5.get(ch, "00000:00000:00000:00000:00000")
                    self._render(glyph)
                    utime.sleep(delay / 1000.0)
                if count > 0:
                    count -= 1
            if clear:
                self.clear()

        if callback:
            callback()


display = Display()
