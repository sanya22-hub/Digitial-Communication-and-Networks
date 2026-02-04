EE673A – Assignment 1  
Digital Communication Networks  
Submission by: Sanya (220970)

--------------------------------------------------

This submission contains implementations for:
1. Basics of Socket Programming (UDP & TCP)
2. UDP Chat Application with Mobile Phone
3. Simple Mail Client using SMTP over TCP

All programs are written in Python 3.

--------------------------------------------------
Question 1: Basics of Socket Programming
--------------------------------------------------

Files:
- UDP_server.py
- UDP_client.py
- TCP_server.py
- TCP_client.py

Description:
In this task, UDP and TCP client–server applications are implemented.
The client sends a line of text to the server, the server converts it to
uppercase, and sends it back to the client.

Steps to Run:

UDP:
1. Open two terminals.
2. In the first terminal, run:
   python3 UDP_server.py
3. In the second terminal, run:
   python3 UDP_client.py
4. Enter a message in the client terminal.
5. The server responds with the uppercase version of the message.

TCP:
1. Open two terminals.
2. In the first terminal, run:
   python3 TCP_server.py
3. In the second terminal, run:
   python3 TCP_client.py
4. Enter a message in the client terminal.
5. The server responds with the uppercase version of the message.

Note:
- The IP address is set to localhost (127.0.0.1), so no changes are required.

--------------------------------------------------
Question 2: UDP Chat Application
--------------------------------------------------

Files:
- Chatbot_pc.py

Description:
A two-way UDP chat application is implemented between a PC and an
Android phone using the UDP Monitor mobile application. Threading
is used to enable parallel sending and receiving of messages.

Steps to Run:

1. Ensure the PC and mobile phone are connected to the same network
2. Download and open the UDP Monitor app on the Android phone.
3. Note the Phone IP address displayed on the top-left of the app.
4. Set a local port on the phone (e.g., 5005).

PC-side Configuration (in Chatbot_pc.py):
- Set:
  PC_IP = "0.0.0.0"
  PC_PORT = 6006
- Set:
  PHONE_IP = <Phone IP shown in UDP Monitor>
  PHONE_PORT = <Local port set in UDP Monitor>

Phone-side Configuration (in UDP Monitor):
- Set Remote IP = PC IP address
- Set Remote Port = 6006

5. Run the PC code:
   python3 Chatbot_pc.py
6. Messages can now be sent and received from both PC and phone.

--------------------------------------------------
Question 3: Mail Client
--------------------------------------------------

Files:
- Mail_client.py

Description:
A simple mail client is implemented using SMTP over TCP. The client
connects to an SMTP server, authenticates, and sends an email with
subject, cc/bcc, and attachment support.

Steps to Run:

1. Open Mail_client.py.
2. Set the following fields:
   - SENDER_EMAIL
   - SENDER_PASSWORD (app password used during testing)
   - TO_EMAIL
   - CC_EMAIL
   - BCC_EMAIL
3. Modify the email message content if required.
4. Ensure the attachment file exists in the same directory.
5. Run the code:
   python3 Mail_client.py

--------------------------------------------------
