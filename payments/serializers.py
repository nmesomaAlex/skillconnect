from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            'id',
            'proposal',
            'amount',
            'status',
            'transaction_reference',
            'created_at',
            'paid_at'
        ]

        read_only_fields = [
            'id',
            'status',
            'transaction_reference',
            'created_at',
            'paid_at',
            'amount'
        ]

class PaymentStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['status']
