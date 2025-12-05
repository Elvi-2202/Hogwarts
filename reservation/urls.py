from django.urls import path
from .views import ReservationListCreateView, ReservationUpdateDeleteView

urlpatterns = [
    path("", ReservationListCreateView.as_view(), name="booking-list-create"),
    path("<int:pk>/", ReservationUpdateDeleteView.as_view(), name="booking-detail"),
]
