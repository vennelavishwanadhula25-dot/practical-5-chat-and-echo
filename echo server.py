
import socket
import threading

def handle_client(client_socket, client_address):
    print("Connected:", client_address)

    while True:
        try:
            message = client_socket.recv(1024).decode()

            if not message:
                break

            print(f"Client {client_address}: {message}")

            # Send the same message back
            client_socket.send(message.encode())

        except:
            break

    print("Disconnected:", client_address)
    client_socket.close()


# Create TCP server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind server to IP and port
server_socket.bind(('0.0.0.0', 5000))

# Listen for multiple connections
server_socket.listen()

print("Echo Server started...")
print("Waiting for multiple clients...")

while True:
    client_socket, client_address = server_socket.accept()

    # Create a separate thread for each client
    client_thread = threading.Thread(
        target=handle_client,
        args=(client_socket, client_address)
    )

    client_thread.start()
