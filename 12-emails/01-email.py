# Sending e-mail with Python

### SMTP - Simple Mail Transfer Protocol ###
# Servers
# gmail (pswd needed) - smtp.gmail.com
# Yahoo Mail          - smtp.mail.yahoo.com
# Outlook/Hotmail     - smtp-mail.outlook.com
# AT&T                - smtp.mail.att.net (port 465)
# Verizon             - smtp.verizon.net (port 465)
# Comcast             - smtp.comcast.net

import smtplib

smt_object = smtplib.SMTP('smtp.mail.yahoo.com',587) # Port: 465/587
smt_object.ehlo() # Server connection
smt_object.starttls()

email = ""
pswd = ""
#import getpass
#pswd = getpass.getpass("Password: ")

### Sending Mail ###
from_address = email
to_address = email
subject = "Black cat, white cat"
date='9/1/2025'
message_text = "This is a beginning of a beautiful friendship."
msg = "From: %s\nTo: %s\nSubject: %s\nDate: %s\n\n%s" % (from_address, to_address, subject, date, message_text)
try :
    server = smtplib.SMTP("smtp.mail.yahoo.com",587)
    server.ehlo() # Server connection
    server.starttls()
    server.login(str(email),str(pswd))
    server.sendmail(from_address, to_address)
    server.quit()    
    print("OK, the mail was sent.")
except :
    print("NOK, can\'t send the Email")

### Receiving Mail ###
import imaplib

M = imaplib.IMAP4_SSL('imap.gmail.com')
import getpass
user = input("Enter your email: ")
# Remember , you may need an app password if you are a gmail user
password = getpass.getpass("Enter your password: ")
M.login(user,password)
print(M.list())
# Connect to your inbox
M.select("inbox")

# Searching Mail
# Use if you get an error saying limit was reached
imaplib._MAXLINE = 10000000
# Restart your kernel and run the following:
import imaplib
import getpass
M = imaplib.IMAP4_SSL('imap.gmail.com')
user = input("Enter your email: ")
password = getpass.getpass("Enter your password: ")
M.login(user,password)
# Connect to your inbox
M.select("inbox")
typ ,data = M.search(None,'SUBJECT "this is a test email for python"')
# typ, data = M.fetch(data[0],"(RFC822)")
result, email_data = M.fetch(data[0],"(RFC822)")
raw_email = email_data[0][1]
raw_email_string = raw_email.decode('utf-8')

# We can use the built in email library to help parse this raw string.
import email
email_message = email.message_from_string(raw_email_string)
for part in email_message.walk():
    if part.get_content_type() == "text/plain":
        body = part.get_payload(decode=True)
        print(body)