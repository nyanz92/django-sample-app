# myapp/models.py

from django.db import models

class Item(models.Model):
    """Represents a simple item with a name and creation date."""
    item_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # This makes the object easier to read in the Django admin
        return self.item_name