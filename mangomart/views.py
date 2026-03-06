from rest_framework.decorators import api_view
from rest_framework.response import Response

from mangomart.serializers import MangoInventorySerializer
from .models import MangoInventory
## from .serializers import MangoInventorySerializer

@api_view(['GET'])
def get_mango_inventory_list(request):
    # Retrieve all mango inventory records from the database
    mangoinventory = MangoInventory.objects.all().values()  # Use .values() to get a list of dictionaries instead of model instances
    
     
    # Return the serialized data as a JSON response
    return Response(list(mangoinventory))



@api_view(['POST'])
def add_mango_inventory(request):
    
    serrializer = MangoInventorySerializer(data=request.data)

    if serrializer.is_valid():
        serrializer.save()
        return Response(serrializer.data, status=201)
    
    return Response(serrializer.errors, status=400)


@api_view(['DELETE'])
def delete_mango_inventory(request, id):
    try:
        mango = MangoInventory.objects.get(mango_id=id)
        mango.delete()
        return Response({'message': 'Mango inventory deleted successfully'}, status=204)
    except MangoInventory.DoesNotExist:
        return Response({'error': 'Mango inventory not found'}, status=404)


@api_view(['PATCH'])
def update_mango_inventory(request, id):
    try:
        mango = MangoInventory.objects.get(mango_id=id)
    except MangoInventory.DoesNotExist:
        return Response({'error': 'Mango inventory not found'}, status=404)

    serializer = MangoInventorySerializer(mango, data=request.data, partial=True)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    
    return Response(serializer.errors, status=400)