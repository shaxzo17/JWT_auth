from rest_framework import serializers
from rest_framework.validators import ValidationError
from rest_framework_simplejwt.tokens import RefreshToken
from .models import CustomUser

class RegisterSerializers(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = CustomUser
        fields = ['id' , 'first_name' , 'last_name' , 'username' , 'password' , 'password2' , 'address' , 'email']

    def validate(self, attrs):
        password = attrs.get('password')
        password2 = attrs.get('password2')

        if not password or not password2:
            raise ValidationError('Parollarni to‘liq kiriting!')
        if password != password2:
            raise ValidationError('Parollar mos emas!')

        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')

        user = CustomUser(**validated_data)
        user.set_password(validated_data['password'])
        user.save()
        return user