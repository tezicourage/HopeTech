
import os
import smtplib

from flask import Flask, render_template, request, flash, redirect, url_for
from email.message import EmailMessage

app = Flask(__name__)

# Flask security key
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "development-key-change-this")

# HopeTech email configuration
BUSINESS_EMAIL = "tezikitty4@gmail.com"

SMTP_EMAIL = os.environ.get("SMTP_EMAIL")
SMTP_PASSWORD = os.environ.get("SMTP_APP_PASSWORD")


# HOME PAGE
@app.route('/')
def home():
    return render_template('index.html')


# CONTACT PAGE
@app.route('/contact', methods=['GET', 'POST'])
def contact():

    if request.method == 'POST':

        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        subject = request.form.get('subject', '').strip()
        message = request.form.get('message', '').strip()

        if not all([name, email, phone, subject, message]):
            flash('Please complete all the required fields.', 'error')
            return redirect(url_for('contact'))

        if not SMTP_EMAIL or not SMTP_PASSWORD:
            flash(
                'Email service is not configured. Please contact us through WhatsApp.',
                'error'
            )
            return redirect(url_for('contact'))

        try:
            email_message = EmailMessage()

            email_message['Subject'] = (
                'HopeTech Enquiry: ' +
                subject.replace('\r', '').replace('\n', '')
            )

            email_message['From'] = SMTP_EMAIL
            email_message['To'] = BUSINESS_EMAIL
            email_message['Reply-To'] = email

            email_message.set_content(f"""
Hello HopeTech,

You have received a new customer enquiry.

CUSTOMER DETAILS

Full Name: {name}
Email Address: {email}
Phone Number: {phone}

SUBJECT
{subject}

MESSAGE
{message}

--------------------------------
HopeTech Website Contact Form
""")

            with smtplib.SMTP_SSL('smtp.gmail.com', 465, timeout=20) as server:
                server.login(SMTP_EMAIL, SMTP_PASSWORD)
                server.send_message(email_message)

            flash(
                'Your message has been sent successfully! Thank you for contacting HopeTech.',
                'success'
            )

        except (smtplib.SMTPException, OSError):
            flash(
                'Sorry, your message could not be sent. Please try again or contact us through WhatsApp.',
                'error'
            )

        return redirect(url_for('contact'))

    return render_template('contact.html')


# Vercel uses this Flask application
if __name__ == '__main__':
    app.run()
