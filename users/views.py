from django.shortcuts import render
from rest_framework.response import Response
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