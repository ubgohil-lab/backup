import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(("127.0.0.1", 1234))

message = "TIME"
client_socket.send(message.encode())

data = client_socket.recv(1024).decode()
print("Server Time:", data)

client_socket.close()
