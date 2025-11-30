from django.contrib import admin
from .models import Author, Book, Course, Testimonial, Manuscript


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "featured", "price")
    list_filter = ("featured",)
    search_fields = ("title", "author__name")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "level", "price")


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "highlight")


# ✅ NEW: Manuscript Admin
@admin.register(Manuscript)
class ManuscriptAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "submitted_at")
    search_fields = ("title", "author")
    list_filter = ("submitted_at",)

