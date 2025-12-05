from rest_framework import serializers

class RoomSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    capacity = serializers.IntegerField(min_value=1)
    status = serializers.ChoiceField(choices=["available", "under_construction"])

