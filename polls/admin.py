from django.contrib import admin
from .models import Question, Choice

# This creates an inline form for Choices inside Question admin
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3  # Number of empty choice forms to display

# This tells admin to show Question with its Choices inline
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ("question_text", "pub_date")  # Optional: shows these columns in the list view
    search_fields = ["question_text"]  # Optional: adds search box

# Register the models
admin.site.register(Question, QuestionAdmin)