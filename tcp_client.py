import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("127.0.0.1", 8888))

message = input("Enter a message: ")
s.sendall(message.encode())

data = s.recv(1024)
print("Reply from server:", data.decode())

s.close()