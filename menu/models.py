from django.db import models

class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    # Add index for price (used in min/max filter)
    price = models.DecimalField(max_digits=6, decimal_places=2, db_index=True) 
    # Add index for category (used in dropdown and filter)
    category = models.CharField(max_length=50, db_index=True)

    def __str__(self):
        return self.name
