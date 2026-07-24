from django.shortcuts import render
from .serializers import RegisterSerializer,RefreshTokenSerializer,LoginSerializer
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
# Create your views here.


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class ProfileView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request):
        return Response({
            'brand':request.user.brand,
            'model':request.user.model,
            'ram':request.user.ram,
            'storage':request.user.storage,
            'price':request.user.price,
            'in_stock':request.user.in_stock,
        })



class LogoutView(APIView):
    permission_classes=[IsAuthenticated]

    def post(self,request):
        try:
            refresh_token=request.data['refresh']

            token=RefreshToken(refresh_token)

            token.blacklist()

            return Response(
                {'message':'Logout Successfully'},
                status=status.HTTP_205_RESET_CONTENT
                )
        except Exception:
            return Response(
                {'error':'Invalid refresh token'},
                status=status.HTTP_400_BAD_REQUEST
            )



class RefreshTokenView(APIView):
    def post(self,request):
        serializer=RefreshTokenSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data,status=status.HTTP_200_OK)


class LoginAPI(APIView):
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response (serializer.validated_data,status=status.HTTP_200_OK)
    