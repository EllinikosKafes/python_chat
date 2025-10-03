import socket

done = False

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)  #socket object in IPV4 and TCP protocol


server.bind(("127.0.0.1",5000)) #local_host at port 5000

server.listen(1)

print("Server is listening on port 5000...")

# Accept connection
client, addr = server.accept()
print("Connected by", addr)

username = client.recv(1024).decode("utf-8").strip()
print(f"{username} joined the chat!")

# Chat loop
while not done:
    data = client.recv(1024).decode()
    if data == "quit":
        done= True
    print(f"{username}: {data}")
    
    reply = input("You (server): ")
    client.sendall(reply.encode())

client.close()