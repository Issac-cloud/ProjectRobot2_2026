"""Minimal CPython stub for the micro:bit MicroPython API.

This stub is used only by the host-side unit tests. It lets the real
micro:bit program be imported on a PC so that its pure-Python packet parser
can be exercised. It is not flashed to the micro:bit.
"""


class _Display:
    def __init__(self):
        self.value = None

    def clear(self):
        self.value = None

    def show(self, value):
        self.value = value


class _Uart:
    def __init__(self):
        self.buffer = b""

    def init(self, **kwargs):
        self.kwargs = kwargs

    def read(self):
        data, self.buffer = self.buffer, b""
        return data


class _Button:
    def was_pressed(self):
        return False


class _Pin:
    pass


display = _Display()
uart = _Uart()
button_a = _Button()
button_b = _Button()
pin1 = _Pin()
pin2 = _Pin()


def running_time():
    return 0


def sleep(milliseconds):
    return None
