from .models import Review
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