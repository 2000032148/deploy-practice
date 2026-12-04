from django.contrib import admin

# Register your models here.
from .models import PracticeNote, Feedback

admin.site.register(PracticeNote)
admin.site.register(Feedback)