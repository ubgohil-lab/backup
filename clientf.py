import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(("localhost", 1234))

filename = input("Enter file name to download: ")

# Send file name to server
client_socket.send(filename.encode())

# Receive file data
data = client_socket.recv(1024)

# Save received file
if data == b"File not found":
    print("File not found on server.")
else:
    file = open("received_" + filename, "wb")
    file.write(data)
    file.close()
    print("File downloaded successfully.")

client_socket.close()
