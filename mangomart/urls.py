from django.urls import path
from .views import get_mango_inventory_list

urlpatterns = [
    path("mangoinventory/", get_mango_inventory_list, name="get-mango-inventory-list"),
]
