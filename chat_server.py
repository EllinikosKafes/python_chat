import socket
import threading

HOST = '0.0.0.0'   # listen on all available network interfaces
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.settimeout(1)
server.bind((HOST, PORT))
server.listen()

clients = []      # list of client sockets
usernames = {}    # socket → username mapping

# broadcast message to all clients
def broadcast(message, sender_socket=None):
    for client in clients:
        try:
            client.send(message.encode())
        except:
            client.close()
            clients.remove(client)
            usernames.pop(client)

# handle each client
def handle_client(client_socket):
    while True:
        try:
            msg = client_socket.recv(1024).decode()
            if not msg:
                break
            print(msg)
            broadcast(msg, client_socket)
        except:
            break

    username = usernames.get(client_socket, "Unknown")
    print(f"[SERVER]{username} disconnected.")
    broadcast(f"[SERVER]🔴 {username} has left the chat.")
    if client_socket in clients:
        clients.remove(client_socket)
    if client_socket in usernames:
        usernames.pop(client_socket)
    client_socket.close()

# accept new connections
def receive_connections():
    print(f"🚀 Server started on {HOST}:{PORT}")
    try:   
        while True:
            try:
                client_socket, addr = server.accept()
                print(f"✅ Connection from {addr}")
            except :
                continue

            username = client_socket.recv(1024).decode()
            usernames[client_socket] = username
            clients.append(client_socket)
            
                

            print(f"👤 {username} joined the chat.")
            broadcast(f"[SERVER]🟢 {username} joined the chat!")

            client_socket.send("[SERVER] Welcome to the chat!\n".encode())

            thread1 = threading.Thread(target=handle_client, args=(client_socket,))
            thread1.start()

    except KeyboardInterrupt:
        server.close()
        exit(0)    

receive_connections()
