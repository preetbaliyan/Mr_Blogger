# your_app/admin.py
from django.contrib import admin

from .models import Blog  # Import your model

admin.site.register(Blog)
