from rest_framework import serializers

class ReservationSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    room = serializers.IntegerField() 
    house = serializers.ChoiceField(
        choices=["Gryffindor", "Slytherin", "Ravenclaw", "Hufflepuff"]
    )
    start_time = serializers.TimeField()
    end_time = serializers.TimeField()
