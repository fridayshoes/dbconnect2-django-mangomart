from django.urls import path
from .views import add_mango_inventory, delete_mango_inventory, get_mango_inventory_list

urlpatterns = [
    path("mangoinventory/", get_mango_inventory_list, name="get-mango-inventory-list"),
    path("mangoinventory/add/", add_mango_inventory, name="add-mango-inventory"),
    path("mangoinventory/delete/<int:id>/", delete_mango_inventory, name="delete-mango-inventory"),
]
