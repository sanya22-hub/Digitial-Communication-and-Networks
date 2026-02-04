import socket

# Step 1 : Creating a UDP socket 
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Step 2 : Bind socket to IP address and port
server_ip = "127.0.0.1"  
server_port = 12000
server_socket.bind((server_ip, server_port))

print ( "UDP Server is ready to recieve ... ")

#Step 3 : We need to continuously receive data from the client 
while True:
    
    # Receive data and client address
    message, client_address = server_socket.recvfrom(2048)

    # Decode bytes to string
    message = message.decode()

    print("Message received from client:")
    print(message)

    # Convert message to uppercase
    modified_message = message.upper()

    # Send modified message back to client
    server_socket.sendto(modified_message.encode(), client_address)