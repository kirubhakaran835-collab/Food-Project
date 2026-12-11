# api/serializers.py
from rest_framework import serializers
from .models import Restaurant, MenuItem, Order, OrderItem

class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = '__all__'