import csv
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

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

# ============ EMAIL TEMPLATE ============
EMAIL_SUBJECT = "Interactive Workshop:" \
" Vibe Coding - Building and Deploying Real Products with AI"
EMAIL_BODY = """Dear {recipient_name},

I hope you are doing well.

My name is Krish Chitlangia, and I am a Software Engineer at Wells Fargo, one of the world's leading financial services institutions serving millions of customers globally.

Over the past year, I have worked on enterprise-scale software systems involving Java Spring Boot, FastAPI, React, AI-powered platforms, payment systems, cloud deployments, and developer productivity tools. My work has included modernizing production applications, building AI-enabled solutions, developing internal platforms, and contributing to large-scale systems used across the organization.

Beyond my professional experience, I have won multiple national-level hackathons, actively build full-stack products, and have a strong background in problem-solving and software engineering.

I am reaching out to propose an interactive workshop for your students on a topic that is rapidly reshaping the software industry:

## Vibe Coding: Building and Deploying Real Products with AI

The software development landscape is changing faster than ever. Today, developers are increasingly leveraging AI-powered tools such as GitHub Copilot to accelerate development, prototype ideas, and build production-ready applications significantly faster than traditional workflows.

This workshop is designed to provide students with a practical introduction to AI-assisted software development and demonstrate how modern developers can transform an idea into a working web application within hours.

### What Students Will Learn
• What "Vibe Coding" really means and why it is becoming a major trend in software engineering
• How to effectively use GitHub Copilot and AI coding assistants to accelerate development
• Prompt engineering techniques specifically for software development
• Building a modern website from scratch using AI-assisted development workflows
• Understanding how frontend and backend systems interact
• Generating, debugging, and improving code with AI
• Deploying applications using GitHub Pages and other beginner-friendly platforms
• Making projects publicly accessible and portfolio-ready
• Common pitfalls, limitations, and best practices while working with AI tools
• How AI is being used by software engineers in real industry environments

### Workshop Format
The session will be highly interactive and hands-on. Rather than focusing solely on theory, students will build a complete website during the workshop itself and deploy it live so that it becomes publicly accessible on the internet.

Participants will gain firsthand experience in:
• Converting ideas into functional products
• Working alongside AI as a development partner
• Understanding the complete development lifecycle
• Deploying and showcasing projects professionally

### Why This Workshop?
Many students spend months learning technologies before building their first meaningful project. AI-assisted development is changing this paradigm by enabling learners to focus more on problem-solving, creativity, and product thinking.

This workshop aims to bridge the gap between traditional learning and modern industry practices by showing students how to leverage AI responsibly while still understanding the underlying engineering principles.

I would be delighted to collaborate with {institution_name} and customize the session according to the skill level and requirements of your students.

Please let me know if we can schedule a discussion regarding the workshop structure, duration, and logistics.

Thank you for your time and consideration. I look forward to the opportunity to contribute to your students' learning journey.

Warm regards,

Krish Chitlangia
Software Engineer – Wells Fargo
B.Tech, Computer Science and Engineering, VIT Vellore
National-Level Hackathon Winner

Email: krishchitlangia29@gmail.com
Phone: +91-9971320165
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
                recipient_name = row.get('recipient_name', '').strip() or company_name or 'Sir/Madam'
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
                message['From'] = SENDER_EMAIL
                message['To'] = email
                message['Subject'] = subject
                message.attach(MIMEText(body, 'plain'))
                
                try:
                    # Send email
                    server.send_message(message)
                    email_count += 1
                    display_name = recipient_name if recipient_name else company_name
                    print(f"✓ Email sent to {display_name} ({email})")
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
