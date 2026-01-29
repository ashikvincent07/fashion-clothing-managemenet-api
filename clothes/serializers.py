from rest_framework import serializers

from clothes.models import Cloth


class UserSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    username = serializers.CharField()

    email = serializers.EmailField()

    password = serializers.CharField()

class ClothSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField()

    brand = serializers.CharField()

    category = serializers.ChoiceField(choices=Cloth.CATEGORY_CHOICES)

    description = serializers.CharField()

    price = serializers.DecimalField(max_digits=10, decimal_places=2)

    size = serializers.ChoiceField(choices=Cloth.SIZE_CHOICES)

    color = serializers.CharField()

    material = serializers.CharField()

    created_at = serializers.DateTimeField(read_only=True)