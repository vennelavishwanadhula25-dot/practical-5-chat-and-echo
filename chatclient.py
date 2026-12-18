import socket
import threading

def receive_messages():
    reader = client.makefile('r', encoding='utf-8')

    try:
        for message in reader:
            print("\n" + message.strip())
    except (ConnectionError, OSError):
        pass

    print("Disconnected from chat server.")


# Create TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(('127.0.0.1', 6000))

print("Connected to Chat Server!")

# Enter username
username = input("Enter your username: ")

client.sendall((username + "\n").encode())

# Start receiving messages in another thread
thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()

# Send messages
try:
    while True:
        message = input()

        if message.lower() == "/quit":
            client.sendall(b"/quit\n")
            break

        client.sendall((message + "\n").encode())

except (ConnectionError, OSError):
    print("Connection lost.")

finally:
    client.close()
    print("Chat closed.")
    