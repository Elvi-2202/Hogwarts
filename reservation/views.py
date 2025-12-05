from django.http import Http404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import ReservationSerializer
from rooms.views import ROOMS_STORE
from datetime import time

BOOKINGS_STORE = {}
NEXT_BOOKING_ID = 1
HOGWARTS_OPEN = time(8, 0)
HOGWARTS_CLOSE = time(17, 0)

def is_conflicting(start, end, existing_start, existing_end):
    return start < existing_end and end > existing_start

def validate_booking(data):
    start, end, room_id = data["start_time"], data["end_time"], data["room"]
    if start >= end: raise Exception("L'heure de début doit être strictement inférieure à l'heure de fin.")
    if start < HOGWARTS_OPEN or end > HOGWARTS_CLOSE: raise Exception("La réservation doit être entre 08:00 et 17:00.")
    if room_id not in ROOMS_STORE: raise Exception("La salle spécifiée n'existe pas.")
    for booking in BOOKINGS_STORE.values():
        if booking["room"] == room_id and is_conflicting(start, end, booking["start_time"], booking["end_time"]):
            raise Exception("Conflit de réservation pour cette salle.")
    return data

class ReservationListCreateView(APIView):
    def get(self, request):
        return Response(ReservationSerializer(list(BOOKINGS_STORE.values()), many=True).data)

    def post(self, request):
        global NEXT_BOOKING_ID
        serializer = ReservationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = validate_booking(serializer.validated_data)
        data["id"] = NEXT_BOOKING_ID
        BOOKINGS_STORE[NEXT_BOOKING_ID] = data
        NEXT_BOOKING_ID += 1
        return Response(data, status=status.HTTP_201_CREATED)

class ReservationUpdateDeleteView(APIView):
    def get_object(self, pk):
        try: return BOOKINGS_STORE[int(pk)]
        except: raise Http404

    def get(self, request, pk):
        return Response(ReservationSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        booking = self.get_object(pk)
        serializer = ReservationSerializer(instance=booking, data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = validate_booking(serializer.validated_data)
        updated["id"] = booking["id"]
        BOOKINGS_STORE[booking["id"]] = updated
        return Response(updated)

    def delete(self, request, pk):
        del BOOKINGS_STORE[self.get_object(pk)["id"]]
        return Response(status=status.HTTP_204_NO_CONTENT)
