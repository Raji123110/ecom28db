mail_password='kkfe punt jkor uwga'
import smtplib
from email.message import EmailMessage
def send_mail(to,subject,body):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465)
    server.login('yaragarlaraji@gmail.com',mail_password)
    msg=EmailMessage()
    msg['Subject']=subject
    msg['From']='yaragarlaraji@gmail.com'
    msg['To']=to
    msg.set_content(body)
    server.send_message(msg)
    print('msg sent')
    server.close()
    