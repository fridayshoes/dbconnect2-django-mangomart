from django.db import models

# The mango_inventory model represents the inventory of mangos in the system.
# Each attribute becomes a column in the database table.

class MangoInventory(models.Model):
    # AutoField creates an automatically incrementing integer primary key.
    # Setting primary_key=True makes this the table's unique identifier.
    mango_id = models.AutoField(primary_key=True)

    # CharField stores short text. max_length is required.
    mango_name = models.CharField(max_length=100)

    # Origin of the mango (e.g., "London", "HQ", "Building A").
    origin = models.CharField(max_length=100)

    # Variety of the mango.
    variety = models.CharField(max_length=100)

    # __str__ controls how the object appears in Django admin and shell.
    # Returning the mango name makes it easy to read.
    def __str__(self):
        return self.mango_name