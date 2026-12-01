from django.urls import path
from .views import CreateReviewView, ListReviewsView, FreelancerReviewsView, FreelancerRatingView, MyReviewDetailView

urlpatterns = [
    path('create/', CreateReviewView.as_view(), name='create-review'),
    path('list/', ListReviewsView.as_view(), name='list-reviews'),
    path('freelancer/<int:user_id>/', FreelancerReviewsView.as_view(), name='freelancer-reviews'),
    path('freelancer/<int:user_id>/rating/',FreelancerRatingView.as_view(),name='freelancer-rating'),
    path('<int:pk>/manage/', MyReviewDetailView.as_view(), name='manage-review'),
]