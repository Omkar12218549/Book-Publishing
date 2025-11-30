from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=120)
    bio = models.TextField()
    photo = models.ImageField(upload_to="authors/", blank=True, null=True)
    website = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    description = models.TextField()
    cover = models.ImageField(upload_to="books/", blank=True, null=True)
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    published_date = models.DateField(blank=True, null=True)
    featured = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Course(models.Model):
    title = models.CharField(max_length=150)
    overview = models.TextField()
    level = models.CharField(max_length=50, choices=[
        ("Beginner","Beginner"),
        ("Intermediate","Intermediate"),
        ("Advanced","Advanced")
    ])
    duration_weeks = models.IntegerField(default=4)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to="courses/", blank=True, null=True)

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    quote = models.TextField()
    photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    highlight = models.BooleanField(default=False)

    def __str__(self):
        return self.name


# ✅ FIXED MANUSCRIPT MODEL
class Manuscript(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    manuscript = models.FileField(upload_to="manuscripts/")
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
