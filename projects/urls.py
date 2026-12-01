from django.urls import path
from .views import ProjectCreateView, ProjectListView, CompleteProjectView, MyProjectsView, UpdateProjectView, \
    CancelProjectView, ClientDashboardView, SearchProjectsView, ProjectDetailView, ProposalDetailView

urlpatterns = [
    path('create/', ProjectCreateView.as_view(), name='create_project'),
    path('list/', ProjectListView.as_view(), name='project_list'),
    path('<int:project_id>/complete/',CompleteProjectView.as_view(),name='complete-project'),
    path('my-projects/', MyProjectsView.as_view(), name='my-projects'),
    path('<int:pk>/update/',UpdateProjectView.as_view(),name='update-project'),
    path('<int:project_id>/cancel/',CancelProjectView.as_view(),name='cancel-project'),
    path('client/dashboard/',ClientDashboardView.as_view(),name='client-dashboard'),
    path('search/',SearchProjectsView.as_view(),name='search-projects'),
    path('<int:pk>/',ProjectDetailView.as_view(),name='project-detail'),
    path('<int:pk>/',ProposalDetailView.as_view(),name='proposal-detail'),
]