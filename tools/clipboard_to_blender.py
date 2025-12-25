import socket
import time
import pyperclip

HOST = "127.0.0.1"
PORT = 5555

last = ""

print("Gemini → Blender bridge running...")
print("Copy Blender Python code from Gemini to execute.")

while True:
    text = pyperclip.paste()

    if text != last and text.strip().startswith("import bpy"):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((HOST, PORT))
                s.sendall(text.encode("utf-8"))
            print("✔ Sent code to Blender")
            last = text
        except Exception as e:
            print("❌ Error:", e)

    time.sleep(0.8)
