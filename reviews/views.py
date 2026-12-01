from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Review
from .serializers import ReviewSerializer
from django.db.models import Avg, Count
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model

User = get_user_model()


class CreateReviewView(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(reviewer=self.request.user)

class ListReviewsView(generics.ListAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Review.objects.all().order_by('-created_at')

class FreelancerReviewsView(generics.ListAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        freelancer_id = self.kwargs['user_id']

        return Review.objects.filter(
            reviewee_id=freelancer_id
        ).order_by('-created_at')

class FreelancerRatingView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        freelancer = get_object_or_404(
            User,
            id=user_id,
            role='FREELANCER'
        )

        ratings = Review.objects.filter(reviewee=freelancer)

        average_rating = ratings.aggregate(
            average=Avg('rating')
        )['average']

        total_reviews = ratings.count()

        return Response({
            'freelancer': freelancer.username,
            'average_rating': round(average_rating, 2) if average_rating else 0,
            'total_reviews': total_reviews
        })

class MyReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Review.objects.filter(
            reviewer=self.request.user
        )
