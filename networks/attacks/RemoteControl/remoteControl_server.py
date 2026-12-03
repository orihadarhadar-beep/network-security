
import hmac
import os
import socket
import threading
from mouse_and_keyboard.controller import keyboard_lisener_thread,mouse_lisener_thread
from screen.controller import server_screen_thread, exit_df
"""
to run on linox virt run this:
cd ~/remote
source venv/bin/activate
python remoteControl_client.py
"""



PASSWORD = "Remote_control"  
CHANNELS = ("KEYBOARD", "MOUSE", "SCREEN")

def create_server(port = 1337):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(("0.0.0.0", port)) 
    server_socket.listen(5)
    print(f"Listening for new connections")
    return server_socket


def accept_client(server_socket):
    client_socket, client_address = server_socket.accept()
    print(f"Connection established with {client_address}")
    try:
        client_socket.settimeout(5)
        channel, no_use, password = read_line(client_socket).partition(":")
        if channel not in CHANNELS or not hmac.compare_digest(password.encode(), PASSWORD.encode()):
            raise ConnectionError("bad auth")
        client_socket.settimeout(None)
        print(f"Connection established with {client_address} ({channel})")
        return channel, client_socket
    except OSError:
        print(f"Rejected connection from {client_address}")
        client_socket.close()
        return None


def read_line(sock, max_len=128):
    data = b""
    while not data.endswith(b"\n"):
        ch = sock.recv(1)
        if not ch:
            raise ConnectionError("closed")
        data += ch
        if len(data) > max_len:
            raise ConnectionError("line too long")
    return data.decode(errors="ignore").strip()


def accept_all(server_socket):
    sockets = {}
    while len(sockets) < len(CHANNELS):
        result = accept_client(server_socket)
        if result is None:
            continue
        channel, sock = result
        if channel in sockets:
            sockets[channel].close()
        sockets[channel] = sock
    return sockets


def main(server_socket):
    sockets = accept_all(server_socket)

    thread_keyboard = threading.Thread(target=keyboard_lisener_thread, args=(sockets["KEYBOARD"], exit_df), daemon=True)
    thread_keyboard.start()

    thread_mouse = threading.Thread(target=mouse_lisener_thread, args=(sockets["MOUSE"],), daemon=True)
    thread_mouse.start()

    server_screen_thread(sockets["SCREEN"])



if __name__ == "__main__":
    server_socket = create_server()
    try:
        main(server_socket)
    except KeyboardInterrupt:
        print("Ctrl+C detected - shutting down server...")
        server_socket.close()
        os._exit(0)
    