import socket

# Step1 : Create UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# We assigned 12000 port no. in the server code 
server_ip = "127.0.0.1"
server_port = 12000

# Read input from keyboard
message = input("Enter input message from client: ")

# Step 2 : Send message to server
client_socket.sendto(message.encode(), (server_ip, server_port))

# Step 3 : Receive response from server
modified_message, _ = client_socket.recvfrom(2048)

# Step 4 : Decode and print
print("Message received from Server:", modified_message.decode())

# Step 5 : Close socket
client_socket.close()

