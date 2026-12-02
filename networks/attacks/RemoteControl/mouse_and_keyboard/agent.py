import os

from pynput.keyboard import Controller as KeyboardController, Key,KeyCode
from pynput.mouse import Button, Controller as MouseController
import socket
import threading
import pyautogui

SCREEN_W, SCREEN_H = pyautogui.size()
one_comp_print_test = False

def set_one_comp_print_test():
    global one_comp_print_test
    one_comp_print_test = True


def create_client(ip = "127.0.0.1",port = 1337):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Create TCP Socket object
    client_socket.connect((ip, port))
    print("Client connected")
    return client_socket


def keyboard_clicker_thread(client_socket,exit_df = os._exit):
    try:
        keyboard = KeyboardController()
        socket_file = client_socket.makefile("r", encoding="utf-8")
        while True:
            msg = socket_file.readline()
            if not msg:
                break

            parts = msg.rstrip("\n").split(":", 2)
            if len(parts) != 3:
                continue
            action, kind, value = parts

            try:
                if kind == "CHAR":
                    key = value
                elif kind == "SPECIAL":
                    key = getattr(Key, value, None)
                elif kind == "VK":
                    key = KeyCode.from_vk(int(value))
                else:
                    continue

                if key is None:
                    continue

                if action == "DOWN":
                    if one_comp_print_test:
                        print(key + " DOWN")
                    else:
                        keyboard.press(key)
                elif action == "UP":
                    if one_comp_print_test:
                        print(key + " UP")
                    else:
                        keyboard.release(key)
            except Exception as e:
                print(f"Bad key message {msg!r}: {e}")
    except ConnectionError:
        print("Client disconnected")
        exit_df(0)


def mouse_handeler_thread(client_socket, exit_df=os._exit):
    try:
        mouse = MouseController()
        socket_file = client_socket.makefile("r", encoding="utf-8")
        while True:
            message = socket_file.readline()
            if not message:
                break
            try:
                if one_comp_print_test:
                    print(message.strip())
                else:
                    mouse_moves(mouse, message.strip())
                
            except Exception as e:
                print(f"Bad mouse message {message!r}: {e}")
    except ConnectionError:
        print("Client disconnected")
        exit_df(0)


def mouse_moves(mouse,message):
    message = message.split(",")
    type = message[0]

    x = int(float(message[1]) * SCREEN_W)
    y = int(float(message[2]) * SCREEN_H)
    mouse.position = (x, y)

    if type == "click":
        button = getattr(Button, message[3])
        if message[4] == "True":
            mouse.press(button)
        else:
            mouse.release(button)

    elif type == "scroll":
        mouse.scroll(int(float(message[3])), int(float(message[4])))




if __name__ == "__main__":
    ip = input("Enter controller ip: ")
    with create_client(ip) as client_socket0:
        with create_client(ip) as client_socket1:
            thread_keyboard = threading.Thread(target= keyboard_clicker_thread,args=(client_socket0,),daemon=True,)
            thread_keyboard.start()

            thread_mouse = threading.Thread(target= mouse_handeler_thread,args=(client_socket1,),daemon=True,)
            thread_mouse.start()

            thread_mouse.join()
            thread_keyboard.join()
    
