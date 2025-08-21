from rest_framework import serializers
from .models import ToDo
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'full_name']

    def get_full_name(self, obj):
        return obj.get_full_name() or obj.username


class TodoSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)

    class Meta:
        model = ToDo
        fields = ['slug', 'user', 'title', 'description', 'created_at']
        read_only_fields = ['slug', 'user', 'created_at']

    def create(self, validated_data):
        user = self.context['request'].user
        if not user.is_authenticated:
            raise serializers.ValidationError("User must be authenticated to create a ToDo.")
        validated_data['user'] = user
        return super().create(validated_data)
