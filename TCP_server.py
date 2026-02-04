import socket

# Step 1 : Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_ip = "127.0.0.1"
server_port = 13000

# Step 2 : Bind server ip address and port no to the socket
server_socket.bind((server_ip, server_port))

# Listen for incoming connections
server_socket.listen(1)
print("TCP Server is ready to receive...")

while True:
    # Accept connection
    connection_socket, client_address = server_socket.accept()
    print(f"We are connected to {client_address}")

    # Receive data
    message = connection_socket.recv(2048).decode()
    print(f"Message received from client: {message}")

    # Convert to uppercase
    modified_message = message.upper()

    # Send back to client
    connection_socket.send(modified_message.encode())

    # Close connection
    connection_socket.close()
