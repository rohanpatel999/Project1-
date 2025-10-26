import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("127.0.0.1", 8888))
s.listen(1)
print("TCP server running...")

conn, addr = s.accept()
print("Connected by", addr)

while True:
    data = conn.recv(1024)
    if not data:
        break
    print("Received from client:", data.decode())
    reply = "Echo: " + data.decode()
    conn.sendall(reply.encode())

conn.close()
