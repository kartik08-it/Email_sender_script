import pandas as pd
import smtplib
from email.message import EmailMessage
from datetime import datetime

# 🔹 CONFIGURATION
SMTP_SERVER = ""
SMTP_PORT = 587
SENDER_EMAIL = "
SENDER_PASSWORD = ""  # Gmail App Password
ATTACHMENT_PATH = "KartikUpadhayay.pdf" #pdf file name

SUBJECT = "Seeking Opportunities | Full Stack Developer"
BODY = """
Hello,

I hope this message finds you well.

I am writing to explore any current or upcoming opportunities within your organization.
With experience in full-stack development using Laravel, React, and TypeScript, I have worked on
building scalable applications, improving system performance, and delivering reliable solutions.

I have attached my resume for your reference. If there is a suitable opening that matches my
profile, I would be grateful for the opportunity to discuss it further.

Thank you for your time and consideration.

Warm regards,
Kartik
kartiku03@gmail.com
7088586048
"""

LOG_FILE = "update.txt"

# 🔹 Read Excel
df = pd.read_excel("hr.xlsx")

success_count = 0
fail_count = 0

# 🔹 Open log file
with open(LOG_FILE, "w", encoding="utf-8") as log:
    log.write(f"Email Sending Log - {datetime.now()}\n")
    log.write("=" * 50 + "\n\n")

    try:
        # 🔹 SMTP Login
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
    except Exception as e:
        log.write(f"❌ SMTP Login Failed: {e}\n")
        raise SystemExit("SMTP login failed")

    # 🔹 Send Emails
    for email in df['email']:
        try:
            msg = EmailMessage()
            msg['From'] = SENDER_EMAIL
            msg['To'] = email
            msg['Subject'] = SUBJECT
            msg.set_content(BODY)

            with open(ATTACHMENT_PATH, 'rb') as f:
                msg.add_attachment(
                    f.read(),
                    maintype='application',
                    subtype='pdf',
                    filename='KartikUpadhayay.pdf'
                )

            server.send_message(msg)
            success_count += 1
            log.write(f"✅ SUCCESS: {email}\n")
            print(f"Email sent to {email}")

        except Exception as e:
            fail_count += 1
            log.write(f"❌ FAILED: {email} | Reason: {e}\n")
            print(f"Failed to send email to {email}")

    server.quit()

    # 🔹 Summary
    log.write("\n" + "=" * 50 + "\n")
    log.write(f"Total Emails   : {len(df)}\n")
    log.write(f"Sent Successfully : {success_count}\n")
    log.write(f"Failed            : {fail_count}\n")

print("✅ Process completed. Check update.txt for details.")
