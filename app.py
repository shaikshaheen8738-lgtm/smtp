####################
#Step-1 import required modules
####################

# smtplib is used to send emails using smtp protocol

import smtplib

# used to read environment variables

import os

# load_dotenv loads variables from the .env file

from  dotenv import load_dotenv

#Step-2 Load environment variables from .env file

load_dotenv()

####################
#Step-3 Fetch email configuration
####################

#smtp server address

EMAIL_HOST = os.getenv("EMAIL_HOST")

#smtp port number(587 is used fro TLS encryption)

EMAIL_PORT = int(os.getenv("EMAIL_PORT"))

#Sender email address

EMAIL_USER = os.getenv("EMAIL_USER")

#Sender email password / App Password

EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

#Step-4 list of recipients

#EMAIL will be sent to each address in this list

recipients = [
    "ssofi123www@gmail.com",
    "shaiksabihashaik10@gmail.com",
    "shaikheenaparveen10@gmail.com",
    "shaikayesha41117@gmail.com",
    "saesha7794@gmail.com",
]

#Step-5 define the mail message(proper format)

message = """Subject : Python Training Notification

Hello,

This your friend Shaik.Shaheen.

hello howe are you.
i hope you are all doing good.

I need your reply.

Regards,
Shaik.Shaheen,
shaikshaheen8738@gmail.com
"""

#step-6 Create SMTP connection

#connect to SMTP server using host and port

server = smtplib.SMTP(EMAIL_HOST,EMAIL_PORT)

#Enable tls encryption for secure communication

server.starttls()


#Step-7 Login to the email server

#Authenticate using sender email and password from .env

server.login(EMAIL_USER, EMAIL_PASSWORD)

#Step-8 Send email to multiple recipients

#loop through each recipient email address

for receiver in recipients:

    #Send email
    #sendmail(sender,receiver,message)
    server.sendmail(
        EMAIL_USER,
        receiver,
        message
    )

    #print confirmation after sending each email

    print(f"email sent successfully to {receiver}")

#Step-9 Close SMTP connection
#Always close the connection after sending emails
server.quit()