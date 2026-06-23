# Email Bulk Sender

A Python script to send templated emails to multiple recipients from a CSV file.

## Setup

### 1. Configure Email Settings
Edit `send_emails.py` and update these lines with your email details:

```python
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_app_password"
```

**For Gmail Users:**
- Enable 2-Factor Authentication
- Generate an [App Password](https://myaccount.google.com/apppasswords)
- Use the 16-character app password instead of your regular password

**For Other Email Providers:**
- Update `SMTP_SERVER` and `SMTP_PORT` accordingly

### 2. Prepare Your CSV File
Your CSV must have these columns:
- `recipient_name` - Name of the person receiving the email
- `institution_name` - Name of the institution/company
- `email` - Email address to send to

Example:
```
recipient_name,institution_name,email
Dr. Amit Patel,Indian Institute of Technology Delhi,amit.patel@iitd.ac.in
Prof. Sarah Singh,Delhi University,sarah.singh@du.ac.in
```

### 3. Customize Email Content
Edit the `EMAIL_SUBJECT` and `EMAIL_BODY` in `send_emails.py` to match your needs.

**Available Placeholders:**
- `{recipient_name}` - Replaced with the recipient's name from CSV
- `{institution_name}` - Replaced with the institution name from CSV

### 4. Run the Script
```bash
python send_emails.py
```

### Environment variables (recommended)
Set sensitive values in environment variables instead of hardcoding them.

PowerShell:
```powershell
$env:SENDER_EMAIL = "you@example.com"
$env:SENDER_PASSWORD = "your_app_password_or_api_key"
$env:SMTP_SERVER = "smtp.gmail.com"
$env:SMTP_PORT = "587"
```

Linux / macOS (bash):
```bash
export SENDER_EMAIL="you@example.com"
export SENDER_PASSWORD="your_app_password_or_api_key"
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
```

If you set `SMTP_PORT` to `465` the script will use an implicit SSL connection automatically.

Quick connectivity test (Python):
```python
import os, smtplib
server = None
port = int(os.environ.get('SMTP_PORT', '587'))
if port == 465:
	server = smtplib.SMTP_SSL(os.environ['SMTP_SERVER'], port)
else:
	server = smtplib.SMTP(os.environ['SMTP_SERVER'], port)
	server.starttls()
server.login(os.environ['SENDER_EMAIL'], os.environ['SENDER_PASSWORD'])
print('OK')
server.quit()
```

### Use a .env file (optional)
You can store credentials in a `.env` file to avoid exporting environment variables every session. Copy the example and update values:

PowerShell:
```powershell
Copy-Item .env.example .env
notepad .env
```

Linux / macOS:
```bash
cp .env.example .env
nano .env
```

The project includes `requirements.txt` with `python-dotenv`. Install it and the script will auto-load `.env` if available:
```bash
pip install -r requirements.txt
```

## Features
- ✓ Reads data from CSV file
- ✓ Replaces placeholders automatically
- ✓ Sends personalized emails
- ✓ Shows success/failure status for each email
- ✓ Error handling and logging

## Notes
- The script sends emails one by one
- Check console output for delivery status
- Be cautious with bulk emails to avoid spam filters
- Test with a small recipient list first
