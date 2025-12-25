bl_info = {
    "name": "Gemini MCP",
    "author": "Gemini MCP",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "Object Menu",
    "description": "Gemini MCP Blender Bridge",
    "category": "Object",
}

import bpy
import socket
import threading

HOST = "127.0.0.1"
PORT = 5555
_server_thread = None
_pending_code = []


def run_pending():
    if _pending_code:
        code = _pending_code.pop(0)
        try:
            exec(code, {"bpy": bpy})
        except Exception as e:
            print("Gemini MCP Exec Error:", e)
    return 0.1  # keep timer alive


def socket_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen(1)
    print("Gemini MCP server listening on port", PORT)

    while True:
        conn, _ = s.accept()
        data = conn.recv(65536).decode("utf-8")
        if data:
            _pending_code.append(data)
        conn.close()


class GEMINI_OT_start_server(bpy.types.Operator):
    bl_idname = "object.gemini_start_server"
    bl_label = "Start Gemini MCP Server"

    def execute(self, context):
        global _server_thread
        if _server_thread is None:
            bpy.app.timers.register(run_pending)
            _server_thread = threading.Thread(
                target=socket_server,
                daemon=True
            )
            _server_thread.start()
            self.report({'INFO'}, "Gemini MCP Server Started")
        else:
            self.report({'WARNING'}, "Server already running")
        return {'FINISHED'}


def menu_func(self, context):
    self.layout.operator(
        GEMINI_OT_start_server.bl_idname,
        icon='PLUGIN'
    )


def register():
    bpy.utils.register_class(GEMINI_OT_start_server)
    bpy.types.VIEW3D_MT_object.append(menu_func)
    print("Gemini MCP addon registered")


def unregister():
    bpy.types.VIEW3D_MT_object.remove(menu_func)
    bpy.utils.unregister_class(GEMINI_OT_start_server)
