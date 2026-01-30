📧 Bulk Email Sender using Python (SMTP)

A simple and efficient Python script to send emails to multiple recipients at once using SMTP credentials.
This tool was created to streamline the process of sending job application emails (CVs/resumes) to multiple HR contacts, saving time and reducing repetitive manual work.

🚀 Features

Send emails to multiple recipients in one run

Uses SMTP authentication (Gmail / Outlook / custom SMTP supported)

Supports:

Custom email subject & body

Attaching CV / Resume files

Easy to configure and extend

Lightweight and beginner-friendly

🧠 Use Case

When actively seeking job opportunities, candidates often need to send the same CV email to many HR professionals or recruiters.
This script automates that process while keeping full control over:

Email content

Recipient list

Attachments

🛠️ Technologies Used

Python 3

smtplib

email.message / email.mime

SMTP (Gmail / Outlook / other providers)

📂 Project Structure (Example)
.
├── script.py
├── recipients.xls
├── resume.pdf
├── README.md

⚙️ Setup & Configuration
1️⃣ Clone the repository
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

2️⃣ Configure SMTP credentials

Inside the script:

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL = "your_email@example.com"
PASSWORD = "your_app_password"


⚠️ Important:

Use App Passwords (recommended)

Never hard-code real credentials in public repositories

3️⃣ Add recipients

Store recipient emails in a list or file:

hr1@example.com
hr2@example.com
hr3@example.com

4️⃣ Attach your CV

Place your resume file in the project directory and reference it in the script.

5️⃣ Run the script
python script.py

🔐 Security Best Practices

Do NOT commit real SMTP credentials

Use environment variables or .env files

Enable 2-factor authentication on your email account

Use App Passwords instead of your main password

📌 Customization Ideas

Personalize email body per recipient

Add HTML email support

Add logging for success/failure

Schedule emails using cron or task scheduler

⚠️ Disclaimer

This tool is intended for legitimate professional use only, such as job applications or business communication.
Do not use it for spam or unsolicited emails.
