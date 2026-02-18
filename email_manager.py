import smtplib
import imaplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import json
import os

class EmailManager:
    def __init__(self):
        # Use AppData folder for config files
        app_data = os.path.join(os.path.expanduser("~"), "AppData", "Local", "Gemy")
        os.makedirs(app_data, exist_ok=True)
        self.config_file = os.path.join(app_data, "email_config.json")
        
        self.config = self.load_config()
    
    def load_config(self):
        """Load email configuration"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return {}
    
    def save_config(self, email_address, password, smtp_server="smtp.gmail.com", 
                   smtp_port=587, imap_server="imap.gmail.com"):
        """Save email configuration"""
        self.config = {
            "email": email_address,
            "password": password,
            "smtp_server": smtp_server,
            "smtp_port": smtp_port,
            "imap_server": imap_server
        }
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f)
        return "✅ Email configured successfully!"
    
    def send_email(self, to_email, subject, body):
        """Send an email"""
        if not self.config:
            return "❌ Email not configured. Use: 'setup email your@email.com password'"
        
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.config['email']
            msg['To'] = to_email
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))
            
            # Send email
            server = smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port'])
            server.starttls()
            server.login(self.config['email'], self.config['password'])
            server.send_message(msg)
            server.quit()
            
            return f"✅ Email sent to {to_email}!"
        except Exception as e:
            return f"❌ Error sending email: {str(e)}"
    
    def check_unread_count(self):
        """Check number of unread emails"""
        if not self.config:
            return "❌ Email not configured"
        
        try:
            mail = imaplib.IMAP4_SSL(self.config['imap_server'])
            mail.login(self.config['email'], self.config['password'])
            mail.select('inbox')
            
            status, messages = mail.search(None, 'UNSEEN')
            unread_count = len(messages[0].split())
            
            mail.close()
            mail.logout()
            
            return f"📧 You have {unread_count} unread email(s)"
        except Exception as e:
            return f"❌ Error checking emails: {str(e)}"
    
    def get_latest_emails(self, count=5):
        """Get latest emails"""
        if not self.config:
            return "❌ Email not configured"
        
        try:
            mail = imaplib.IMAP4_SSL(self.config['imap_server'])
            mail.login(self.config['email'], self.config['password'])
            mail.select('inbox')
            
            status, messages = mail.search(None, 'ALL')
            email_ids = messages[0].split()
            latest_ids = email_ids[-count:] if len(email_ids) >= count else email_ids
            
            result = f"📧 Latest {len(latest_ids)} email(s):\n\n"
            
            for email_id in reversed(latest_ids):
                status, msg_data = mail.fetch(email_id, '(RFC822)')
                msg = email.message_from_bytes(msg_data[0][1])
                
                subject = msg['subject']
                from_email = msg['from']
                
                result += f"From: {from_email}\n"
                result += f"Subject: {subject}\n"
                result += "-" * 40 + "\n"
            
            mail.close()
            mail.logout()
            
            return result
        except Exception as e:
            return f"❌ Error fetching emails: {str(e)}"
    
    def execute_command(self, command):
        """Execute email commands"""
        cmd = command.lower()
        
        # Setup email
        if "setup email" in cmd or "configure email" in cmd:
            parts = command.split()
            if len(parts) >= 4:
                email_addr = parts[2]
                password = parts[3]
                return self.save_config(email_addr, password)
            return "Usage: 'setup email your@email.com your_password'"
        
        # Send email
        elif "send email" in cmd:
            # Format: send email to user@example.com subject Hello body This is a test
            try:
                parts = command.split()
                to_idx = parts.index("to") + 1
                subject_idx = parts.index("subject") + 1
                body_idx = parts.index("body") + 1
                
                to_email = parts[to_idx]
                subject = " ".join(parts[subject_idx:body_idx-1])
                body = " ".join(parts[body_idx:])
                
                return self.send_email(to_email, subject, body)
            except:
                return "Usage: 'send email to user@example.com subject Your Subject body Your message'"
        
        # Check unread
        elif "check email" in cmd or "unread email" in cmd:
            return self.check_unread_count()
        
        # Get latest emails
        elif "latest email" in cmd or "recent email" in cmd:
            return self.get_latest_emails()
        
        return None
