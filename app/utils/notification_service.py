"""
Notification Service - Phase 8
Real SMTP email and SMS gateway for system alerts.
Uses environment variables for credentials — no hardcoded secrets.
"""
import os
import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

logger = logging.getLogger(__name__)


class NotificationService:
    """Production-ready notification gateway for Email and SMS alerts."""

    @staticmethod
    def send_email(recipient, subject, body):
        """
        Send an email using SMTP.
        Falls back to logging if SMTP credentials are not configured.
        """
        smtp_host = os.environ.get('SMTP_HOST', '')
        smtp_port = int(os.environ.get('SMTP_PORT', '587'))
        smtp_user = os.environ.get('SMTP_USER', '')
        smtp_password = os.environ.get('SMTP_PASSWORD', '')
        smtp_from = os.environ.get('SMTP_FROM', smtp_user or 'noreply@eventflow.org')

        if not smtp_host or not smtp_user:
            # No SMTP configured — log the attempt for audit trail
            logger.warning(
                f"[EMAIL-NO-CONFIG] SMTP not configured. Would send to: {recipient} | Subject: {subject}"
            )
            logger.info(f"[EMAIL-BODY] {body}")
            return False

        try:
            msg = MIMEMultipart()
            msg['From'] = smtp_from
            msg['To'] = recipient
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))

            with smtplib.SMTP(smtp_host, smtp_port) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(smtp_user, smtp_password)
                server.sendmail(smtp_from, recipient, msg.as_string())

            logger.info(f"[EMAIL-SENT] To: {recipient} | Subject: {subject}")
            return True

        except Exception as e:
            logger.error(f"[EMAIL-FAILED] To: {recipient} | Error: {str(e)}")
            return False

    @staticmethod
    def send_sms(phone_number, message):
        """
        Send an SMS via HTTP API gateway (e.g., Twilio, MSG91).
        Ready for API key configuration via environment variables.
        Falls back to logging if credentials are not configured.
        """
        sms_api_key = os.environ.get('SMS_API_KEY', '')
        sms_api_url = os.environ.get('SMS_API_URL', '')
        sms_sender_id = os.environ.get('SMS_SENDER_ID', 'EVNTFL')

        if not sms_api_key or not sms_api_url:
            logger.warning(
                f"[SMS-NO-CONFIG] SMS gateway not configured. Would send to: {phone_number}"
            )
            logger.info(f"[SMS-BODY] {message}")
            return False

        try:
            import requests
            payload = {
                'api_key': sms_api_key,
                'sender': sms_sender_id,
                'to': phone_number,
                'message': message
            }
            response = requests.post(sms_api_url, json=payload, timeout=10)
            if response.status_code == 200:
                logger.info(f"[SMS-SENT] To: {phone_number}")
                return True
            else:
                logger.error(f"[SMS-FAILED] To: {phone_number} | Status: {response.status_code}")
                return False

        except Exception as e:
            logger.error(f"[SMS-FAILED] To: {phone_number} | Error: {str(e)}")
            return False

    @classmethod
    def notify_security_alert(cls, user_email, alert_details):
        """Send a standard security alert to a specific user."""
        subject = f"Security Alert: Event Planner and Approval System - {datetime.now().strftime('%d %b %Y')}"
        body = (
            f"Hello,\n\n"
            f"A security event was detected on your account:\n{alert_details}\n\n"
            f"If this wasn't you, please contact the System Administrator immediately."
        )
        return cls.send_email(user_email, subject, body)

    @classmethod
    def notify_tampering_alert(cls):
        """
        Phase 8 Task #9: Send LOG TAMPERING alert to ALL admin users
        via Email and SMS when integrity reset switch is toggled.
        """
        from app.models.user import User, UserRole

        admins = User.query.filter_by(role=UserRole.Admin).all()
        subject = "LOG TAMPERING DETECTED: Log integrity compromised!! RESPOND URGENTLY!!!"
        body = (
            "ALERT: LOG TAMPERING DETECTED\n\n"
            "The audit log integrity verification has detected a mismatch.\n"
            "Log integrity has been compromised and an integrity reset was performed.\n\n"
            "RESPOND URGENTLY — investigate the audit trail immediately.\n\n"
            f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            "— Event Planner and Approval System"
        )
        sms_body = "LOG TAMPERING DETECTED: Log integrity compromised!! RESPOND URGENTLY!!!"

        sent_count = 0
        for admin in admins:
            if admin.email:
                cls.send_email(admin.email, subject, body)
                sent_count += 1
            if admin.contact_number:
                cls.send_sms(admin.contact_number, sms_body)

        logger.info(f"[TAMPERING-ALERT] Notified {sent_count} admin(s) via Email/SMS.")
        return sent_count
