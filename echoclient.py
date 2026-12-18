
import socket

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect(('127.0.0.1', 5000))

print("Connected to Echo Server!")

while True:
    message = input("Enter message (type exit to quit): ")

    if message.lower() == "exit":
        break

    # Send message
    client_socket.send(message.encode())

    # Receive echoed response
    response = client_socket.recv(1024).decode()

    print("Echo from Server:", response)

client_socket.close()
print("Disconnected from server.")
