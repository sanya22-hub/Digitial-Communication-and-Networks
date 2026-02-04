import socket
import threading

# -------------------- CONFIGURATION --------------------

PC_IP = "0.0.0.0"          # For all interfaces 
PC_PORT = 6006             # Port on PC

PHONE_IP = "172.17.23.153" # UDP monitor ip given on top left 
PHONE_PORT = 5005          # Port chosen in UDP Monitor

BUFFER_SIZE = 2048

# ------------------------------------------------------

# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((PC_IP, PC_PORT))


print(f"[PC] is istening on port {PC_PORT}")
print("[PC] Chat started. Type messages below:\n")

# Thread 1: Receive messages from phone
def receive_messages():
    while True:
        data, addr = sock.recvfrom(BUFFER_SIZE)
        print(f"\n[Phone]: {data.decode()}\n> ", end="")

# Thread 2: Send messages to phone
def send_messages():
    while True:
        message = input("> ")
        sock.sendto(message.encode(), (PHONE_IP, PHONE_PORT))

# Create threads
receive_thread = threading.Thread(target=receive_messages)
send_thread = threading.Thread(target=send_messages)

# Start threads
receive_thread.start()
send_thread.start()
