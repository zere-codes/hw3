from .models import Review, ShoppingCart
from rest_framework import serializers
class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = [
            'id',
            'username',
            'stars',
            'comment',
            'recommended',
            'created_at'
        ]
        read_only_fields = ['username']

class ShoppingCartSerializer(serializers.ModelSerializer):
    app_name = serializers.ReadOnlyField(source='app.name')

    price=serializers.DecimalField(
        source='app.price',
        max_digits=6,
        decimal_places=2
    )
    class Meta:
        model = ShoppingCart
        fields = [
            'app_name',
            'price_when_added',
            'add_time',
            'price',
        ]