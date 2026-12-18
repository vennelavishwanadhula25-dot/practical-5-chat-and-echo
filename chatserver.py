import socket
import threading

clients = []
lock = threading.Lock()

def broadcast(message):
    with lock:
        for client in clients[:]:
            try:
                client.sendall(message)
            except:
                clients.remove(client)
                client.close()


def handle_client(client, address):
    print("Connected:", address)

    try:
        # Receive username
        username = client.makefile('r', encoding='utf-8').readline().strip()

        if not username:
            return

        with lock:
            clients.append(client)

        broadcast(f"{username} joined the chat!\n".encode())

        # Receive and broadcast messages
        reader = client.makefile('r', encoding='utf-8')

        for message in reader:
            message = message.strip()

            if message.lower() == "/quit":
                break

            if message:
                print(username + ": " + message)

                broadcast(
                    f"{username}: {message}\n".encode()
                )

    except (ConnectionError, OSError):
        pass

    finally:
        with lock:
            if client in clients:
                clients.remove(client)

        broadcast(f"{username} left the chat.\n".encode())

        client.close()
        print("Disconnected:", address)


# Create TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind server
server.bind(('0.0.0.0', 6000))

# Listen for clients
server.listen()

print("Chat Server Started!")
print("Waiting for clients...")

while True:
    client, address = server.accept()

    thread = threading.Thread(
        target=handle_client,
        args=(client, address)
    )

    thread.start()