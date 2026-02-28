import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ("127.0.0.1", 1234)

message = "Hello Server!"
client_socket.sendto(message.encode(), server_address)

data, _ = client_socket.recvfrom(1024)
print("Message from server:", data.decode())

client_socket.close()
