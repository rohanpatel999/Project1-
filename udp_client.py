import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_ip = "127.0.0.1"
server_port = 9999

message = input("Enter a message: ")
s.sendto(message.encode(), (server_ip, server_port))

data, _ = s.recvfrom(1024)
print("Reply from server:", data.decode())

s.close()
