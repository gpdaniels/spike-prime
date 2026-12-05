import simulator_time, simulator_gui

def sleep(seconds):
    end = simulator_time.monotonic() + seconds
    while True:
        if getattr(simulator_gui, "stop_requested", False) or getattr(simulator_gui, "closing", False):
            raise simulator_gui.ScriptStopped()
        if getattr(simulator_gui, "ready", False):
            simulator_gui.window.update_idletasks()
            simulator_gui.window.update()
            for port, att in list(simulator_gui.ports.items()):
                if att:
                    att.window.update_idletasks()
                    att.window.update()
                    att.update()
        rem = end - simulator_time.monotonic()
        if rem <= 0:
            break
        simulator_time.sleep(min(0.01, rem))
