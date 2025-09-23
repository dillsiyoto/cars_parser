from rest_framework import serializers
from car_adverts.models import Advert, AdvertImage, City


class AdvertImageSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(
        read_only=True
    )

    class Meta:
        model = AdvertImage
        fields = ["id", "image"]


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ["id", "title", "alias"]


class AdvertSerializer(serializers.ModelSerializer):
    city = CitySerializer(
        read_only=True
    )
    advert_images = AdvertImageSerializer(
        many=True, 
        read_only=True
    )

    class Meta:
        model = Advert
        fields = [
            "pk",
            "title",
            "description",
            "price",
            "year_of_issue",
            "characteristics",
            "city",
            "publication_date",
            "advert_images",
        ]
