# myapp/admin.py

from django.contrib import admin
from .models import Item # Import your Item model

# Register your models here.
admin.site.register(Item)