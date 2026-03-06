from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import MangoInventory
## from .serializers import MangoInventorySerializer

@api_view(['GET'])
def get_mango_inventory_list(request):
    # Retrieve all mango inventory records from the database
    mangoinventory = MangoInventory.objects.all().values()  # Use .values() to get a list of dictionaries instead of model instances
    
     
    # Return the serialized data as a JSON response
    return Response(list(mangoinventory))

# Create your views here.
