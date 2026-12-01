from django.urls import path
from .views import ProposalCreateView, ProposalListView, AcceptProposalView, RejectProposalView, MyProposalsView, \
    FreelancerDashboardView, ProposalDetailView

urlpatterns = [
    path('create/', ProposalCreateView.as_view(), name='create_proposal'),
    path('project/<int:project_id>/', ProposalListView.as_view(), name='project_proposals'),
    path('<int:proposal_id>/accept/', AcceptProposalView.as_view(), name='accept_proposal'),
    path('<int:proposal_id>/reject/', RejectProposalView.as_view(), name='reject_proposal'),
    path('my-proposals/', MyProposalsView.as_view(), name='my-proposals'),
    path('freelancer/dashboard/',FreelancerDashboardView.as_view(),name='freelancer-dashboard'),
    path('<int:pk>/', ProposalDetailView.as_view(), name='proposal-detail'),
]