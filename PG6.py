# chekc for open ports in machine

import socket

s = socket.socket()
s.settimeout(5)

result = s.connect_ex(("127.0.0.1",8080))

if result == 0:
    print("Open")
else:
    print("Close")

s.close()