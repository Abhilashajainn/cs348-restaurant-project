from django.urls import path
from . import views

urlpatterns = [
    # Use 'menu_list' as the name for the main page
    path('', views.menu_list, name='menu_list'),
    path('menu/', views.menu_list, name='menu_list'),
    
    # URL for adding an item
    path('add/', views.menu_add, name='menu_add'),
    
    # URL for editing an item (e.g., /edit/5/)
    path('edit/<int:pk>/', views.menu_edit, name='menu_edit'),
    
    # URL for deleting an item (e.g., /delete/5/)
    path('delete/<int:pk>/', views.menu_delete, name='menu_delete'),
    
    # URL for your new report
    path('report/', views.report, name='report'),
]
