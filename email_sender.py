"""
Email Sender - Send emails using SMTP
Supports Gmail, Outlook, and other SMTP servers
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from typing import List, Optional


class EmailSender:
    """Email sender class with SMTP support"""
    
    # Common SMTP servers
    SMTP_SERVERS = {
        'gmail': ('smtp.gmail.com', 587),
        'outlook': ('smtp-mail.outlook.com', 587),
        'yahoo': ('smtp.mail.yahoo.com', 587),
    }
    
    def __init__(self, smtp_server: str, port: int, email: str, password: str):
        """
        Initialize email sender
        
        Args:
            smtp_server: SMTP server address
            port: SMTP port (usually 587 for TLS)
            email: Your email address
            password: Your email password or app password
        """
        self.smtp_server = smtp_server
        self.port = port
        self.email = email
        self.password = password
    
    @classmethod
    def from_provider(cls, provider: str, email: str, password: str):
        """
        Create EmailSender from common email provider
        
        Args:
            provider: 'gmail', 'outlook', or 'yahoo'
            email: Your email address
            password: Your email password or app password
        """
        if provider.lower() not in cls.SMTP_SERVERS:
            raise ValueError(f"Provider must be one of: {list(cls.SMTP_SERVERS.keys())}")
        
        server, port = cls.SMTP_SERVERS[provider.lower()]
        return cls(server, port, email, password)
    
    def send_email(self, to_email: str, subject: str, body: str, 
                   is_html: bool = False, attachments: Optional[List[str]] = None):
        """
        Send an email
        
        Args:
            to_email: Recipient email address
            subject: Email subject
            body: Email body (text or HTML)
            is_html: Whether body is HTML
            attachments: List of file paths to attach
        """
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add body
            msg.attach(MIMEText(body, 'html' if is_html else 'plain'))
            
            # Add attachments
            if attachments:
                for file_path in attachments:
                    if os.path.isfile(file_path):
                        with open(file_path, 'rb') as f:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(f.read())
                            encoders.encode_base64(part)
                            part.add_header(
                                'Content-Disposition',
                                f'attachment; filename= {os.path.basename(file_path)}'
                            )
                            msg.attach(part)
            
            # Connect and send
            print(f"Connecting to {self.smtp_server}:{self.port}...")
            with smtplib.SMTP(self.smtp_server, self.port) as server:
                server.starttls()
                print("Logging in...")
                server.login(self.email, self.password)
                print(f"Sending email to {to_email}...")
                text = msg.as_string()
                server.sendmail(self.email, to_email, text)
            
            print(f"[OK] Email sent successfully to {to_email}!")
            return True
            
        except smtplib.SMTPAuthenticationError:
            print("[ERROR] Authentication failed. Check your email and password.")
            print("  For Gmail, you may need to use an App Password.")
            return False
        except Exception as e:
            print(f"[ERROR] Error sending email: {e}")
            return False
    
    def send_bulk_emails(self, recipients: List[str], subject: str, body: str,
                         is_html: bool = False):
        """
        Send emails to multiple recipients
        
        Args:
            recipients: List of recipient email addresses
            subject: Email subject
            body: Email body
            is_html: Whether body is HTML
        """
        print(f"Sending emails to {len(recipients)} recipients...")
        success_count = 0
        
        for recipient in recipients:
            if self.send_email(recipient, subject, body, is_html):
                success_count += 1
        
        print(f"\n[OK] Sent {success_count}/{len(recipients)} emails successfully")
        return success_count


def main():
    """Main function - demonstrates email sending"""
    print("=" * 50)
    print("Email Sender - Python Automation Script")
    print("=" * 50)
    
    print("\nThis script demonstrates email sending functionality.")
    print("\nTo use this script, you need:")
    print("  1. Email credentials (email and password)")
    print("  2. For Gmail: Enable 'Less secure app access' or use App Password")
    print("  3. For Outlook: Use your regular password or App Password")
    
    print("\n" + "=" * 50)
    print("Example usage:")
    print("=" * 50)
    print("""
# For Gmail:
sender = EmailSender.from_provider('gmail', 'your_email@gmail.com', 'your_app_password')
sender.send_email('recipient@example.com', 'Test Subject', 'Hello, this is a test email!')

# For Outlook:
sender = EmailSender.from_provider('outlook', 'your_email@outlook.com', 'your_password')
sender.send_email('recipient@example.com', 'Test Subject', 'Hello, this is a test email!')

# With HTML content:
html_body = '<h1>Hello</h1><p>This is an <b>HTML</b> email.</p>'
sender.send_email('recipient@example.com', 'HTML Email', html_body, is_html=True)

# With attachments:
sender.send_email('recipient@example.com', 'Email with Attachment', 
                  'Please find attached.', attachments=['file.pdf'])
    """)
    
    print("\nNote: For security reasons, this demo doesn't send actual emails.")
    print("Uncomment and configure the code below to send real emails.")
    
    # Uncomment and configure to send real emails:
    # sender = EmailSender.from_provider('gmail', 'your_email@gmail.com', 'your_password')
    # sender.send_email('recipient@example.com', 'Test Email', 'This is a test email!')


if __name__ == "__main__":
    main()

