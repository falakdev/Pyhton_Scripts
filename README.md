# Python Automation Scripts Collection

A collection of practical Python automation scripts for common tasks including web scraping, file organization, and email sending.

## 📁 Project Structure

```
python_scripts/
├── web_scraper.py      # Web scraping automation
├── file_organizer.py   # File organization by extension
├── email_sender.py     # Email sending with SMTP
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🚀 Features

### 1. Web Scraper (`web_scraper.py`)
- Scrapes websites and extracts:
  - Page title
  - All links with their text
  - Paragraph content
- Saves data to JSON format
- Handles errors gracefully

**Usage:**
```python
from web_scraper import scrape_website

# Scrape a website
data = scrape_website('https://example.com', 'output.json')
```

### 2. File Organizer (`file_organizer.py`)
- Organizes files by extension
- Creates folders automatically
- Handles duplicate file names
- Provides summary of organized files

**Usage:**
```python
from file_organizer import organize_files

# Organize files in a directory
organize_files('path/to/directory', organize_by='extension')
```

### 3. Email Sender (`email_sender.py`)
- Send emails via SMTP
- Supports Gmail, Outlook, Yahoo
- HTML email support
- File attachment support
- Bulk email sending

**Usage:**
```python
from email_sender import EmailSender

# For Gmail
sender = EmailSender.from_provider('gmail', 'your_email@gmail.com', 'app_password')
sender.send_email('recipient@example.com', 'Subject', 'Email body')

# With HTML
html_body = '<h1>Hello</h1><p>This is HTML email.</p>'
sender.send_email('recipient@example.com', 'Subject', html_body, is_html=True)

# With attachments
sender.send_email('recipient@example.com', 'Subject', 'Body', 
                  attachments=['file.pdf', 'image.jpg'])
```

## 📦 Installation

1. **Clone or download this repository**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## 🔧 Setup

### For Email Sender:

**Gmail:**
- Enable 2-Factor Authentication
- Generate an App Password: https://myaccount.google.com/apppasswords
- Use the App Password (not your regular password)

**Outlook:**
- Use your regular password or generate an App Password
- App Password: https://account.microsoft.com/security

**Yahoo:**
- Generate an App Password: https://login.yahoo.com/account/security

## 📝 Examples

### Run Web Scraper:
```bash
python web_scraper.py
```

### Run File Organizer:
```bash
python file_organizer.py
```

### Run Email Sender:
```bash
python email_sender.py
```

## ⚠️ Important Notes

1. **Web Scraper**: Always respect website's `robots.txt` and terms of service. Use responsibly.

2. **File Organizer**: Creates new folders and moves files. Test on a copy of your files first.

3. **Email Sender**: 
   - Never commit credentials to version control
   - Use environment variables for sensitive data
   - For production, consider using email services like SendGrid or AWS SES

## 🛠️ Requirements

- Python 3.7+
- See `requirements.txt` for package dependencies

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📧 Contact

For questions or suggestions, please open an issue on the repository.

