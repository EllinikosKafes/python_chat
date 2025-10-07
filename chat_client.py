import socket
import threading

HOST = '127.0.0.1'   # change this to your server IP if on LAN
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()
            if not message:
                break
            print(message)
        except:
            print("⚠️ Disconnected from server.")
            break

# start listening thread
threading.Thread(target=receive_messages, daemon=True).start()

# send username first
username = input("Enter your username: ")
client.send(username.encode())

# main loop for sending messages
while True:
    msg = input("")
    if msg.lower() == "exit":
        client.close()
        break
    client.send(f"{username}: {msg}".encode())
