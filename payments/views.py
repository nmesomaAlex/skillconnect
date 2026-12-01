from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.exceptions import PermissionDenied
from .models import Payment
from .serializers import PaymentSerializer, PaymentStatusSerializer
from django.db.models import Q


class PaymentCreateView(generics.CreateAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        proposal = serializer.validated_data['proposal']
        user = self.request.user

        if proposal.project.client != user:
            raise PermissionDenied(
                "Only the project owner can create this payment."
            )

        if proposal.status != 'ACCEPTED':
            raise PermissionDenied(
                "Payment can only be created for an accepted proposal."
            )

        if Payment.objects.filter(proposal=proposal).exists():
            raise PermissionDenied(
                "A payment already exists for this proposal."
            )

        serializer.save(amount=proposal.proposed_budget)

class PaymentDetailView(generics.RetrieveAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        payment = super().get_object()
        user = self.request.user

        if (
            payment.proposal.project.client != user
            and payment.proposal.freelancer != user
        ):
            raise PermissionDenied(
                "You cannot view this payment."
            )

        return payment

class PaymentListView(generics.ListAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        return Payment.objects.filter(
            Q(proposal__project__client=user) |
            Q(proposal__freelancer=user)
        ).order_by('-created_at')

class PaymentStatusUpdateView(generics.UpdateAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentStatusSerializer
    permission_classes = [IsAdminUser]
