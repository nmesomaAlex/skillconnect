from rest_framework import generics, status
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from .models import Message
from .serializers import MessageSerializer
from projects.models import Project
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response


class SendMessageView(generics.CreateAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        project = serializer.validated_data['project']
        receiver = serializer.validated_data['receiver']
        sender = self.request.user


        if sender != project.client and not project.proposal.filter(
            freelancer=sender,
            status='ACCEPTED'
        ).exists():
            raise PermissionDenied(
                "You are not allowed to send messages for this project."
            )

        if receiver != project.client and not project.proposals.filter(
            freelancer=receiver,
            status='ACCEPTED'
        ).exists():
            raise PermissionDenied(
                "The receiver is not a participant in this project."
            )

        if sender == receiver:
            raise PermissionDenied(
                "You cannot send a message to yourself."
            )

        serializer.save(sender=sender)

class ProjectMessageListView(generics.ListAPIView):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        project_id = self.kwargs['project_id']

        project = get_object_or_404(
            Project,
            id=project_id
        )

        user = self.request.user

        is_client = project.client == user

        is_freelancer = project.proposals.filter(
            freelancer=user,
            status='ACCEPTED'
        ).exists()

        if not is_client and not is_freelancer:
            raise PermissionDenied(
                "You cannot view messages for this project."
            )

        return Message.objects.filter(
            project=project
        ).order_by('created_at')

class MarkMessageAsReadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, message_id):
        message = get_object_or_404(
            Message,
            id=message_id
        )

        if message.receiver != request.user:
            raise PermissionDenied(
                "You can only mark messages sent to you as read."
            )

        message.is_read = True
        message.save()

        return Response(
            {"message": "Message marked as read."},
            status=status.HTTP_200_OK
        )
