import smtplib
from email.message import EmailMessage
import ssl
import os

# ---------------- CONFIG ----------------
# Set this as per your configurations
SMTP_SERVER = "smtp.cc.iitk.ac.in"
SMTP_PORT = 465

SENDER_EMAIL = "mymail"
SENDER_PASSWORD = "mypassword"

TO_EMAIL = "person1@iitk.ac.in"
CC_EMAIL = "person2@iitk.ac.in"
BCC_EMAIL = "person3@iitk.ac.in"

ATTACHMENT_PATH = "Attachment.pdf"

# ---------------- EMAIL ----------------

msg = EmailMessage()
msg["From"] = "kavita22@iitk.ac.in"
msg["To"] = TO_EMAIL
msg["Cc"] = CC_EMAIL
msg["Subject"] = "EE673 Sanya's Assignment"

msg.set_content(
    "Hello,\n"
    "I am trying my EE673 assignemnt.\n"
    "Please do inform me personally on Whatsapp that you received my mail\n"
    "Regards \n "
    "Sanya"
)

# -------- Attachment --------

with open(ATTACHMENT_PATH, "rb") as f:
    file_data = f.read()
    file_name = os.path.basename(ATTACHMENT_PATH)

msg.add_attachment(
    file_data,
    maintype="application",
    subtype="octet-stream",
    filename=file_name
)

# -------- SMTP Connection --------

context = ssl.create_default_context()

with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
    server.login(SENDER_EMAIL, SENDER_PASSWORD)

    server.send_message(
        msg,
        from_addr=SENDER_EMAIL,
        to_addrs=[TO_EMAIL, CC_EMAIL, BCC_EMAIL]
    )

print("Email sent successfully!")
