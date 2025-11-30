from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.core.mail import EmailMessage
from django.conf import settings

from .models import Manuscript

# ==============================
# BASIC PAGES
# ==============================
def home(request):
    return render(request, "main/home.html")

def books(request):
    return render(request, "main/books.html")

def courses(request):
    return render(request, "main/courses.html")

def about(request):
    return render(request, "main/about.html")

def publish(request):
    return render(request, "main/publish.html")

# ==============================
# JOIN PAGE — SEND MAIL
# ==============================
def join(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")

        subject = "New Community Join Request"
        message = f"Name: {name}\nEmail: {email}"

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            ["yomee469@gmail.com"],   # your email
            fail_silently=False,
        )

        return render(request, "main/join.html", {"success": True})

    return render(request, "main/join.html")

# ==============================
# COURSE ENROLLMENT — SEND MAIL
# ==============================
def enroll(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        course = request.POST.get("course")
        message = request.POST.get("message")

        subject = f"New Course Enrollment: {course}"
        body = f"""
A new student has enrolled!

Name: {name}
Email: {email}
Course: {course}
Message: {message}
"""

        send_mail(
            subject,
            body,
            settings.EMAIL_HOST_USER,
            ["omkaryadav786.ag@gmail.com"],
            fail_silently=False,
        )

        return render(request, "main/courses.html", {"enroll_success": True})

    return redirect("courses")

# ==============================
# 📘 MANUSCRIPT SUBMISSION
# ==============================
def submit(request):
    if request.method == "POST":

        title = request.POST.get("title")
        author = request.POST.get("author")
        user_email = request.POST.get("email")    # <-- Added this
        file = request.FILES.get("manuscript")

        # Save in database
        manuscript = Manuscript.objects.create(
            title=title,
            author=author,
            manuscript=file
        )

        # Email Notification
        subject = "📘 New Manuscript Submitted"
        message = f"""
A new manuscript was submitted:

Title: {title}
Author: {author}
User Email: {user_email}

Check the Django admin panel to view/download the manuscript.
"""

        try:
            email = EmailMessage(
                subject,
                message,
                settings.EMAIL_HOST_USER,         # sender
                ["yomee469@gmail.com"],           # admin receiving email
            )

            # attach manuscript file
            email.attach(file.name, file.read(), file.content_type)

            email.send(fail_silently=False)

            print("📧 Email sent successfully!")

            return render(request, "main/submit.html", {
                "success": True,
                "message": "Your manuscript was submitted and email notification sent!"
            })

        except Exception as e:
            print("❌ Email sending failed:", e)
            return render(request, "main/submit.html", {
                "success": False,
                "error": "Manuscript saved, but email sending failed."
            })

    return render(request, "main/submit.html")