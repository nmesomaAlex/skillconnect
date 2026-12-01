from rest_framework import serializers
from .models import Message


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = [
            'id',
            'project',
            'sender',
            'receiver',
            'content',
            'is_read',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'sender',
            'is_read',
            'created_at'
        ]