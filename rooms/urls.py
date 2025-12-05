from django.urls import path
from .views import RoomListCreateView, RoomUpdateDeleteView

urlpatterns = [
    path("", RoomListCreateView.as_view(), name="room-list-create"),
    path("<int:pk>/", RoomUpdateDeleteView.as_view(), name="room-detail"),
]
