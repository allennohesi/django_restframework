from rest_framework import serializers
from upskill.models import AuthUser
from django.contrib.auth.hashers import make_password


class LoginSerializer(serializers.Serializer):
    """
    Serializer for user login
    """
    username = serializers.CharField(required=True, help_text="Your username")
    password = serializers.CharField(required=True, write_only=True, style={'input_type': 'password'}, help_text="Your password")


class AuthUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    
    class Meta:
        model = AuthUser
        fields = '__all__'
        extra_kwargs = {
            'is_active': {'default': 1, 'required': False},
            'is_staff': {'default': 0, 'required': False},
            'is_superuser': {'default': 0, 'required': False},
        }
    
    def create(self, validated_data):
        # Hash the password before saving
        validated_data['password'] = make_password(validated_data['password'])
        
        # Set defaults if not provided
        validated_data.setdefault('is_active', 1)
        validated_data.setdefault('is_staff', 0)
        validated_data.setdefault('is_superuser', 0)
        
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        # Hash password if it's being updated
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data['password'])
        
        return super().update(instance, validated_data)

