from django.http import Http404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RoomSerializer

ROOMS_STORE = {}
NEXT_ROOM_ID = 1

class RoomListCreateView(APIView):
    def get(self, request):
        return Response(RoomSerializer(list(ROOMS_STORE.values()), many=True).data)

    def post(self, request):
        global NEXT_ROOM_ID
        serializer = RoomSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        data["id"] = NEXT_ROOM_ID
        ROOMS_STORE[NEXT_ROOM_ID] = data
        NEXT_ROOM_ID += 1
        return Response(data, status=status.HTTP_201_CREATED)

class RoomUpdateDeleteView(APIView):
    def get_object(self, pk):
        try: return ROOMS_STORE[int(pk)]
        except: raise Http404

    def get(self, request, pk):
        return Response(RoomSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        room = self.get_object(pk)
        serializer = RoomSerializer(instance=room, data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = serializer.validated_data
        updated["id"] = room["id"]
        ROOMS_STORE[room["id"]] = updated
        return Response(updated)

    def patch(self, request, pk):
        room = self.get_object(pk)
        serializer = RoomSerializer(instance=room, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        ROOMS_STORE[room["id"]] = {**room, **serializer.validated_data}
        return Response(ROOMS_STORE[room["id"]])

    def delete(self, request, pk):
        room = self.get_object(pk)
        if room.get("status") != "under_construction":
            return Response({"detail": "La salle doit être 'under_construction' pour être supprimée."}, 
                          status=status.HTTP_400_BAD_REQUEST)
        del ROOMS_STORE[room["id"]]
        return Response(status=status.HTTP_204_NO_CONTENT)
