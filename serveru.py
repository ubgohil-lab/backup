import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_socket.bind(("127.0.0.1", 1234))

print("UDP Server is waiting...")

message, client_address = server_socket.recvfrom(1024)
print("Message from client:", message.decode())

reply = "hi client, message received."
server_socket.sendto(reply.encode(), client_address)

server_socket.close()
