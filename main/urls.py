from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("books/", views.books, name="books"),
    path("courses/", views.courses, name="courses"),
    path("submit/", views.submit, name="submit"),
    path("about/", views.about, name="about"),
    path("join/", views.join, name="join"),
    # path("publish/", views.publish, name="publish"),
    path("publish/", views.publish, name="publish"),
    path('enroll/', views.enroll, name='enroll'),
    path("submit/", views.submit, name="submit-manuscript"),
    
]
