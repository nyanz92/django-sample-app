# myapp/forms.py

from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    """
    A ModelForm automatically creates form fields 
    that correspond to the Item model fields.
    """
    class Meta:
        model = Item
        # Specify which fields from the model should be included in the form
        fields = ['item_name'] 
        
        # You can optionally customize labels or widgets here:
        # labels = {'item_name': 'New Task Name'}