from django.urls import path
from .views import PaymentCreateView,PaymentDetailView,PaymentListView, PaymentStatusUpdateView

urlpatterns = [
    path('create/', PaymentCreateView.as_view(), name='create-payment'),
    path('<int:pk>/', PaymentDetailView.as_view(), name='payment-detail'),
    path('list/', PaymentListView.as_view(), name='payment-list'),
    path('<int:pk>/update-status/', PaymentStatusUpdateView.as_view(), name='payment-status-update'),
]