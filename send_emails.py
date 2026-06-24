import csv
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
import time
from email.utils import formataddr


# Optional: load environment variables from a .env file if python-dotenv is installed
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

# ============ EMAIL CONFIGURATION ============
# Read sensitive values from environment variables when available
SENDER_EMAIL = os.environ.get("SENDER_EMAIL")
SENDER_PASSWORD = os.environ.get("SENDER_PASSWORD")  # prefer env var
SMTP_SERVER = os.environ.get("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
RESUME_PATH = "Krish_Chitlangia_Resume.pdf"

# ============ EMAIL TEMPLATE ============
EMAIL_SUBJECT = "Software Engineer Candidate | Wells Fargo Intern | ICPC Regionalist"
EMAIL_BODY = """Hi {recipient_name},

I hope you are doing well.

My name is Krish Chitlangia, a Computer Science graduate from VIT Vellore (CGPA 9.17). I am currently exploring Software Development Engineer opportunities and wanted to reach out regarding any roles at {company_name} that may align with my background.

I recently completed my internship at WELLS FARGO, where I worked on enterprise-scale backend systems and AI-driven platforms.

Some highlights of my experience include:

• Reengineering a SWIFT payment platform from MuleSoft to Java Spring Boot,including integrations, data processing, and testing.
• Building Agentic AI solutions using LangGraph and MCP with integrations across GitHub, JIRA, Confluence, Splunk, and Elasticsearch.
• Developed and modernized internal platforms using Java, Python (FastAPI), and React, delivering workflow automation, entitlement provisioning, and production-grade backend services.
• Contributing to Harness-driven OpenShift CI/CD deployments and modernization of production applications.

In addition to my industry experience, I have a strong competitive programming background. I am an ICPC REGIONALIST (qualified for both Amritapuri and Chennai Regionals), a CODEFORCES SPECIALIST, and a 3★ CodeChef programmer. These experiences have strengthened my problem-solving abilities and software engineering fundamentals.

Given my background in backend engineering, AI-powered systems, and competitive programming, I would be grateful if you could let me know of any suitable openings or upcoming opportunities. If you feel my profile could be a good fit, I would sincerely appreciate your consideration or a referral.

I have attached my resume for your review and would be thankful for any guidance you can provide.

Thank you for your time and consideration.

Best regards,

Krish Chitlangia
+91 9971320165
[krishchitlangia1414@gmail.com](mailto:krishchitlangia1414@gmail.com)
LinkedIn: https://www.linkedin.com/in/krish-c-860871134/
"""

# ============ READ CSV AND SEND EMAILS ============
def send_emails_from_csv(csv_file):
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            # Initialize SMTP connection (support implicit SSL on port 465)
            if SMTP_PORT == 465:
                server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
                server.login(SENDER_EMAIL, SENDER_PASSWORD)
            else:
                server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
                server.starttls()
                server.login(SENDER_EMAIL, SENDER_PASSWORD)
            
            email_count = 0
            
            for row in reader:
                # Support multiple CSV schemas with sensible fallbacks
                company_name = row.get('company_name', '').strip()
                recipient_name = row.get('recipient_name', '').strip()

                if not recipient_name:
                    recipient_name = "Recruiter"
                institution_name = row.get('institution_name', '').strip() or company_name
                email = row.get('email', '').strip()

                # Prepare mapping for safe template formatting
                mapping = {
                    'company_name': company_name,
                    'recipient_name': recipient_name,
                    'institution_name': institution_name,
                }

                # Replace placeholders with actual values
                subject = EMAIL_SUBJECT.format(**mapping)
                body = EMAIL_BODY.format(**mapping)
                
                # Create message
                message = MIMEMultipart()
                message['From'] = formataddr(("Krish Chitlangia", SENDER_EMAIL))
                message['To'] = email
                message['Subject'] = subject
                message.attach(MIMEText(body, 'plain'))
                
                try:
                    # Send email
                    with open(RESUME_PATH, "rb") as f:
                        attach = MIMEApplication(f.read(), _subtype="pdf")
                        attach.add_header(
                            "Content-Disposition",
                            "attachment",
                            filename=os.path.basename(RESUME_PATH)
                        )
                        message.attach(attach)
                    server.send_message(message)
                    email_count += 1
                    display_name = recipient_name if recipient_name else company_name
                    print(f"✓ Email sent to {display_name} ({email})")

                    time.sleep(15)
                except Exception as e:
                    display_name = recipient_name if recipient_name else company_name
                    print(f"✗ Failed to send email to {display_name} ({email}): {str(e)}")
            
            server.quit()
            print(f"\n✓ Successfully sent {email_count} emails!")
            
    except FileNotFoundError:
        print(f"Error: CSV file '{csv_file}' not found!")
    except Exception as e:
        print(f"Error: {str(e)}")

# ============ RUN THE SCRIPT ============
if __name__ == "__main__":
    # Replace 'companies.csv' with your actual CSV file path if different
    send_emails_from_csv('companies.csv')
