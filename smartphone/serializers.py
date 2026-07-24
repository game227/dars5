from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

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



class LoginSerializer(serializers.Serializer):
    username=serializers.CharField()
    password=serializers.CharField(wride_only=True)

    def post(self,attrs):
        username=attrs.data.get('username')
        password=attrs.data.get('password')

        smart=Smart.objects.filter(username=username,password=password)

        if smart is None:
            return Response({'error':'Invalid credentials'},status=status.HTTP_401_UNAUTHORIZED)


class RefreshTokenSerializer(serializers.Serializer):
    refresh=serializers.CharField()

    def validate(self, attrs):
        refresh_token=attrs.get('refresh')

        try:
            token=RefreshToken(refresh_token)
            return {
                'access':str(token.access_token)
            }
        except Exception:
            raise serializers.ValidationError('Invalid refresh token')


