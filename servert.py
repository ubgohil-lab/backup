import socket
import datetime   


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


server_socket.bind(("127.0.0.1", 1234))


server_socket.listen(5)

print("Time Server is waiting for connection...")

while True:
    conn, addr = server_socket.accept()
    print("Connected to:", addr)

    
    request = conn.recv(1024).decode()
    print("Client requested:", request)


    if request.lower() == "time":
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn.send(current_time.encode())
    else:
        conn.send("Invalid Request".encode())

    conn.close()
