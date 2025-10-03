import socket

done = False
# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 5000))

print("Connected to the server!")

username = input("Type in your username:")
client_socket.sendall(username.encode())

# Chat loop
while not done:
    message = input(f"{username}: ")
    client_socket.sendall(message.encode())

    data = client_socket.recv(1024).decode()
    if data=="quit":
        done = True
    else:
        print("Server:", data)
