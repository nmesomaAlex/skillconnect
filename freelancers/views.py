from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsFreelancer
from .models import FreelancerProfile
from .serializers import FreelancerProfileSerializer


class FreelancerProfileCreateView(generics.CreateAPIView):
    queryset = FreelancerProfile.objects.all()
    serializer_class = FreelancerProfileSerializer
    permission_classes = [IsAuthenticated, IsFreelancer]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class FreelancerProfileView(generics.RetrieveAPIView):
    queryset = FreelancerProfile.objects.all()
    serializer_class = FreelancerProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return FreelancerProfile.objects.get(user=self.request.user)

class FreelancerProfileListView(generics.ListAPIView):
    serializer_class = FreelancerProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = FreelancerProfile.objects.all()

        skills = self.request.query_params.get('skills')
        location = self.request.query_params.get('location')

        if skills:
            queryset = queryset.filter(
                skills__icontains=skills
            )

        if location:
            queryset = queryset.filter(
                location__icontains=location
            )

        return queryset
class FreelancerProfileDetailView(generics.RetrieveAPIView):
    queryset = FreelancerProfile.objects.all()
    serializer_class = FreelancerProfileSerializer
    permission_classes = [IsAuthenticated]

class FreelancerProfileUpdateView(generics.UpdateAPIView):
    queryset = FreelancerProfile.objects.all()
    serializer_class = FreelancerProfileSerializer
    permission_classes = [IsAuthenticated, IsFreelancer]

    def get_object(self):
       return FreelancerProfile.objects.get(user=self.request.user)

class FreelancerProfileDeleteView(generics.DestroyAPIView):
    queryset = FreelancerProfile.objects.all()
    serializer_class = FreelancerProfileSerializer
    permission_classes = [IsAuthenticated, IsFreelancer]

    def get_object(self):
        return FreelancerProfile.objects.get(user=self.request.user)
