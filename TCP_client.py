import socket

# Step 1 : Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_ip = "127.0.0.1" 
server_port = 13000

# Step 2 : Connect to server
client_socket.connect((server_ip, server_port))

# Step 3 : Read input
message = input("Enter message from the client: ")

# Step 4 : Send message
client_socket.send(message.encode())

# Step 5 : Receive response
modified_message = client_socket.recv(2048).decode()

print("Mesaage received from Server:", modified_message)

# Close socket
client_socket.close()
