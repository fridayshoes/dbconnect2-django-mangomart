from rest_framework import serializers
from .models import MangoInventory

class MangoInventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MangoInventory
        fields = '__all__' 