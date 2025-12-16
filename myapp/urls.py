# myapp/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # The main item list view
    path('', views.index, name='index'), 
    
    # The new view for adding items
    path('add/', views.add_item, name='add_item'),

    # New Path for Editing: 'pk' (Primary Key) captures the item's ID
    path('edit/<int:pk>/', views.edit_item, name='edit_item'),

    # New Path for Deleting
    path('delete/<int:pk>/', views.delete_item, name='delete_item'),
]