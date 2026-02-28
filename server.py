import socket
import time

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(("127.0.0.1", 1234))
print("socket is created")

server_socket.listen(1)
print("Server is waiting for connections...")

while True:
    client_socket, addr = server_socket.accept()
    print("Connected to:", addr)

    time.sleep(10)

    data = client_socket.recv(1024).decode()
    print("Client says:", data)

    client_socket.send("Message received.".encode())

    client_socket.close()   
