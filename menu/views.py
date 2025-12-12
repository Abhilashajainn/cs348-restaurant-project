from django.shortcuts import render, redirect, get_object_or_404
from .models import MenuItem
from .forms import MenuItemForm
from django.db import transaction
from django.db.models import Q # Used for complex queries
import time

# READ: Show all menu items
def menu_list(request):
    items = MenuItem.objects.all().order_by('name')
    return render(request, 'menu/menu_list.html', {'items': items})

def menu_add(request):
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                form.save()
                # 2. Add this "pause" to simulate a long transaction
                time.sleep(10) 
            return redirect('menu_list')
    else:
        form = MenuItemForm()
    return render(request, 'menu/menu_edit.html', {'form': form, 'is_new': True})


# UPDATE: Edit an existing item
def menu_edit(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm(instance=item)
    return render(request, 'menu/menu_edit.html', {'form': form, 'is_new': False})

# DELETE: Remove an item
def menu_delete(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    item.delete()
    return redirect('menu_list')

# REPORT: Your new filterable report
def report(request):
    items = []
    # Get the filter_type and filter_value from the URL (e.g., ?filter_type=category&filter_value=Thai)
    filter_type = request.GET.get('filter_type', '')
    filter_value = request.GET.get('filter_value', '')

    query_made = False

    if filter_type and filter_value:
        query_made = True
        if filter_type == 'category':
            # Case-insensitive search for category
            items = MenuItem.objects.filter(category__icontains=filter_value)
        
        elif filter_type == 'min_price':
            try:
                # Find items with price Greater Than or Equal To (gte) the value
                items = MenuItem.objects.filter(price__gte=float(filter_value))
            except ValueError:
                items = [] # If they type 'abc' for price, return no results
        
        elif filter_type == 'max_price':
            try:
                # Find items with price Less Than or Equal To (lte) the value
                items = MenuItem.objects.filter(price__lte=float(filter_value))
            except ValueError:
                items = [] # If they type 'abc' for price, return no results

    # --- THIS IS THE NEW CODE ---
    # Get all unique categories from the database
    # .values_list('category', flat=True) gets just the category names
    # .distinct() ensures each category appears only once
    # .order_by('category') sorts them alphabetically
    all_categories = MenuItem.objects.values_list('category', flat=True).distinct().order_by('category')
    # --- END NEW CODE ---

    return render(request, 'menu/report.html', {
        'items': items,
        'filter_type': filter_type,
        'filter_value': filter_value,
        'query_made': query_made,
        'all_categories': all_categories  # <-- Pass the list to the template
    })
