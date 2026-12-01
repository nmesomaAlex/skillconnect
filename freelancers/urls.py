from django.urls import path
from .views import FreelancerProfileCreateView, FreelancerProfileView, FreelancerProfileListView, \
    FreelancerProfileDetailView, FreelancerProfileUpdateView, FreelancerProfileDeleteView

urlpatterns = [
    path('create/', FreelancerProfileCreateView.as_view(), name='create_profile'),
    path('me/', FreelancerProfileView.as_view(), name='my-profile'),
    path('list/', FreelancerProfileListView.as_view(), name='freelancer-list'),
    path('<int:pk>/', FreelancerProfileDetailView.as_view(), name='freelancer_detail'),
    path('update/', FreelancerProfileUpdateView.as_view(), name='update_profile'),
    path('delete/', FreelancerProfileDeleteView.as_view(), name='delete_profile'),
]