import socket

HOST = "127.0.0.1"
PORT = 5555

code = """
import bpy

# Add a UV sphere at a visible offset
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(3, 0, 1))
obj = bpy.context.view_layer.objects.active
obj.name = "GEMINI_TEST_SPHERE"

print("Sphere created:", obj.name)
"""

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(code.encode("utf-8"))

print("Command sent to Blender")
