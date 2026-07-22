from django.contrib.auth import get_user_model
from rest_framework import serializers

Smart = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Smart
        fields = ['id', 'brand', 'model', 'ram', 'storage', 'price', 'in_stock', 'slug']

    def create(self, validated_data):
        user = Smart.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user
    