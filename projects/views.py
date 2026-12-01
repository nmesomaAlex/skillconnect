from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q
from proposals.models import Proposal
from proposals.serializers import ProposalSerializer
from .models import Project
from .serializer import ProjectSerializer
from accounts.permissions import IsClient
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404


class ProjectCreateView(generics.CreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsClient]

    def perform_create(self, serializer):
        serializer.save(client=self.request.user)

class ProjectListView(generics.ListAPIView):
    queryset = Project.objects.filter(status='OPEN')
    serializer_class = ProjectSerializer
    permission_classes = [AllowAny]

class CompleteProjectView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, project_id):
        project = get_object_or_404(
            Project,
            id=project_id
        )

        if project.client != request.user:
            raise PermissionDenied(
                "Only the project owner can complete this project."
            )

        if project.status != 'IN_PROGRESS':
            return Response({
                'message': 'Only projects in progress can be completed.'
            }, status=400)

        project.status = 'COMPLETED'
        project.save()

        return Response({
            'message': 'Project completed successfully.',
            'status': project.status
        })

class MyProjectsView(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            client=self.request.user
        ).order_by('-created_at')

class UpdateProjectView(generics.UpdateAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            client=self.request.user,
            status='OPEN'
        )

class CancelProjectView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, project_id):
        project = get_object_or_404(
            Project,
            id=project_id
        )

        if project.client != request.user:
            raise PermissionDenied(
                "Only the project owner can cancel this project."
            )

        if project.status != 'OPEN':
            return Response({
                'message': 'Only open projects can be cancelled.'
            }, status=400)

        project.status = 'CANCELLED'
        project.save()

        return Response({
            'message': 'Project cancelled successfully.',
            'status': project.status
        })

class ClientDashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.role != 'CLIENT':
            return Response(
                {"error": "Only clients can access this dashboard."},
                status=403
            )

        projects = Project.objects.filter(
            client=request.user
        )

        total_proposals = Proposal.objects.filter(
            project__client=request.user
        ).count()

        return Response({
            "total_projects": projects.count(),
            "open_projects": projects.filter(status='OPEN').count(),
            "projects_in_progress": projects.filter(status='IN_PROGRESS').count(),
            "completed_projects": projects.filter(status='COMPLETED').count(),
            "cancelled_projects": projects.filter(status='CANCELLED').count(),
            "total_proposals_received": total_proposals
        })

class SearchProjectsView(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Project.objects.filter(status='OPEN')

        search = self.request.query_params.get('search')

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(required_skills__icontains=search)
            )

        return queryset.order_by('-created_at')

class ProjectDetailView(generics.RetrieveAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

class ProposalDetailView(generics.RetrieveAPIView):
    serializer_class = ProposalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        return Proposal.objects.filter(
            Q(freelancer=user) |
            Q(project__client=user)
        )
