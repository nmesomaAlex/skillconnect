from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from .models import Proposal
from .serializers import ProposalSerializer
from accounts.permissions import IsFreelancer, IsClient
from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from projects.models import Project
from django.db.models import Q

class ProposalCreateView(generics.CreateAPIView):
    queryset = Proposal.objects.all()
    serializer_class = ProposalSerializer
    permission_classes = [IsAuthenticated, IsFreelancer]

    def perform_create(self, serializer):
        serializer.save(freelancer=self.request.user)

class ProposalListView(generics.ListAPIView):
    serializer_class = ProposalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        project_id = self.kwargs['project_id']

        return Proposal.objects.filter(
            project_id=project_id,
            project__client=self.request.user
        )

class AcceptProposalView(APIView):
    permission_classes = [IsAuthenticated,  IsClient]

    def post(self, request, proposal_id):
        with transaction.atomic():

            proposal = get_object_or_404(
                Proposal.objects.select_related('project'),
                id=proposal_id
            )

            project = Project.objects.select_for_update().get(
                id=proposal.project_id
            )

            if project.client_id != request.user.id:
                return Response(
                    {"You cannot accept proposals for another client's project."},
                    status=status.HTTP_403_FORBIDDEN
                )

            if project.status != Project.Status.OPEN:
                return Response(
                    {"error": "This project is no longer open."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if proposal.status != Proposal.Status.PENDING:
                return Response(
                    {"error": "This proposal has already been processed."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            proposal.status = Proposal.Status.ACCEPTED
            proposal.save()

            Proposal.objects.filter(
                project=project,
                status=Proposal.Status.PENDING
            ).exclude(id=proposal.id).update(
                status=Proposal.Status. REJECTED
            )

            project.status = Project.Status.IN_PROGRESS
            project.save()

        return Response(
            ProposalSerializer(proposal).data,
            status=status.HTTP_200_OK
        )
class RejectProposalView(APIView):
    permission_classes = [IsAuthenticated, IsClient]

    def post(self, request, proposal_id):
        proposal = get_object_or_404(
            Proposal,
            id=proposal_id
        )

        project = proposal.project

        if project.client != request.user:
            return Response(
                {"error": "You cannot reject proposals for another client's project."},
                status=status.HTTP_403_FORBIDDEN
            )

        if proposal.status != Proposal.Status.PENDING:
            return Response(
                {"error": "This proposal has already been processed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        proposal.status = Proposal.Status.REJECTED
        proposal.save()

        return Response(
            {"message": "Proposal rejected successfully."},
            status=status.HTTP_200_OK
        )

class MyProposalsView(generics.ListAPIView):
    serializer_class = ProposalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Proposal.objects.filter(
            freelancer=self.request.user
        ).order_by('-created_at')

class FreelancerDashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.role != 'FREELANCER':
            return Response(
                {"error": "Only freelancers can access this dashboard."},
                status=403
            )

        proposals = Proposal.objects.filter(
            freelancer=request.user
        )

        return Response({
            "total_proposals": proposals.count(),
            "pending_proposals": proposals.filter(status='PENDING').count(),
            "accepted_proposals": proposals.filter(status='ACCEPTED').count(),
            "rejected_proposals": proposals.filter(status='REJECTED').count(),
            "projects_won": proposals.filter(status='ACCEPTED').count()
        })

class ProposalDetailView(generics.RetrieveAPIView):
    serializer_class = ProposalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        return Proposal.objects.filter(
            Q(freelancer=user) |
            Q(project__client=user)
        )
