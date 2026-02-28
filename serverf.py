
import os
print("Server running from:", os.getcwd())
print("Files in this folder:", os.listdir())

import socket


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(("localhost", 1234))

server_socket.listen(1)
print("Server is waiting for connection...")

conn, addr = server_socket.accept()
print("Connected with", addr)

filename = conn.recv(1024).decode()
print("Client requested file:", filename)

try:
    file = open(filename, "rb")
    data = file.read()
    conn.send(data)
    print("File sent successfully")

except:
    conn.send(b"File not found")
    print("File not found")

conn.close()
server_socket.close()
