from django.core.mail import send_mail
from django.conf import settings

print("Using EMAIL_HOST_USER:", settings.EMAIL_HOST_USER)

send_mail(
    subject="BookHaven Test Email",
    message="If you received this, Gmail SMTP is working!",
    from_email=settings.DEFAULT_FROM_EMAIL,
    recipient_list=[settings.EMAIL_HOST_USER],
    fail_silently=False,
)

print("send_mail() finished — check inbox (and spam).")
