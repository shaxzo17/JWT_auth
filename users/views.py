from os import access

from django.contrib.auth import authenticate
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .models import CustomUser
from .serializers import RegisterSerializers
from rest_framework.generics import GenericAPIView
from rest_framework import status , permissions
from rest_framework.decorators import permission_classes, api_view


# Create your views here.

class RegisterApi(GenericAPIView):
    permission_classes = [permissions.AllowAny , ]
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializers

    def post(self , request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "data" : serializer.data , 
                "status": status.HTTP_200_OK ,
                "msg": "Siz royxatdan otdingiz "
            })
        return Response({"status":status.HTTP_400_BAD_REQUEST, "error":serializer.errors})


@api_view(['GET' ,])
@permission_classes([permissions.IsAuthenticated])
def test(request):
    return Response('Ishlayabdi')



class LoginApi(APIView):
    permission_classes = [permissions.AllowAny]
    def post(self, request):
        data = request.data
        username = data['username']
        password = data['password']

        if not CustomUser.objects.filter(username=username).exists():
            return Response({
            'error': "Bunde nomda foydalanuvchi yoq !",
            'status': status.HTTP_400_BAD_REQUEST
            })

        user = authenticate(username=username, password=password)
        if user is None:
            return Response({
                'error': "Parol noto‘g‘ri!",
                'status': status.HTTP_400_BAD_REQUEST
            })
        token = RefreshToken.for_user(user)
        data = {
            'refresh': str(token),
            'access': str(token.access_token),
            'status': status.HTTP_200_OK
        }
        return Response(data=data)


class LogoutApi(APIView):
    def post(self, request):
        data = request.data
        try:
            token = RefreshToken(data['refresh'])
            token.blacklist()
            return Response({
                'msg': "Chiqdiz",
                'status': status.HTTP_200_OK
            })
        except Exception as e:
            return Response({
                "error": str(e),
                'status': status.HTTP_400_BAD_REQUEST
            })

class TokenApi(APIView):
    def post(self, request):
        data = request.data
        try:
            token = RefreshToken(data['refresh'])
            return Response({
                'access': str(token.access_token),
                'status': status.HTTP_200_OK
            })
        except Exception as e:
            return Response({
                "error": str(e),
                'status': status.HTTP_400_BAD_REQUEST
            })