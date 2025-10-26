import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 9999))
print("UDP server running...")

while True:
    data, addr = s.recvfrom(1024)
    message = data.decode()
    print("Received from client:", message)
    s.sendto(("Echo: " + message).encode(), addr)
