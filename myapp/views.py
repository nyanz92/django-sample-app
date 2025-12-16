# myapp/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Item # Import the Item model
from .forms import ItemForm # Import the new form class
from datetime import datetime

def index(request):
    """Fetches all items from the database and renders them in the template."""
    
    # 1. Query the database (The Model interaction)
    # .all() fetches all Item objects, ordered by the latest created_at
    all_items = Item.objects.order_by('-created_at')
    
    # 2. Prepare the context dictionary
    context = {
        'current_time': datetime.now(),
        # Add the QuerySet of items to the context
        'item_list': all_items, 
    }
    
    # 3. Render the template with the data
    return render(request, 'myapp/index.html', context)

def add_item(request):
    """
    Handles both displaying the form (GET) and processing the submission (POST).
    """
    # Case 1: Form Submission (POST Request)
    if request.method == 'POST':
        # Create a form instance from the POST data
        form = ItemForm(request.POST) 
        
        if form.is_valid():
            # If valid, save the form data to create a new Item object in the database
            form.save()
            # Redirect the user back to the main list view after a successful save
            return redirect('index') # 'index' is the name we gave to the main view's URL
    
    # Case 2: Initial Form Display (GET Request)
    else:
        # Create an empty form instance
        form = ItemForm()
    
    # This context is used for both POST (if validation fails) and GET (initial display)
    context = {
        'form': form
    }
    return render(request, 'myapp/add_item.html', context)

def edit_item(request, pk):
    """
    Handles displaying and processing the form to edit an existing item.
    """
    # 1. Fetch the existing item object using its Primary Key (pk)
    # If the item doesn't exist, get_object_or_404 raises an HTTP 404 error
    item = get_object_or_404(Item, pk=pk)
    
    # Case 1: Form Submission (POST Request)
    if request.method == 'POST':
        # Create a form instance bound to the POST data AND the existing item instance
        # Binding the instance tells the form to update this specific object upon save.
        form = ItemForm(request.POST, instance=item)
        
        if form.is_valid():
            form.save() # Saves changes to the existing 'item' object
            return redirect('index') 
    
    # Case 2: Initial Form Display (GET Request)
    else:
        # Create a form instance bound to the existing item instance
        # This pre-populates the form fields with the current data.
        form = ItemForm(instance=item)
    
    context = {
        'form': form,
        'item': item # Pass the item object for template context (e.g., showing the name)
    }
    return render(request, 'myapp/edit_item.html', context)

def delete_item(request, pk):
    """
    Deletes the specified item and redirects to the index page.
    Note: We typically avoid showing a GET request confirmation page for simplicity.
    """
    item = get_object_or_404(Item, pk=pk)
    
    # We enforce deletion only via POST for security/safety, but this simple example
    # allows deletion on a direct link click (GET request), which is generally discouraged.
    # For simplicity, we keep it simple here:
    
    item.delete()
    return redirect('index')