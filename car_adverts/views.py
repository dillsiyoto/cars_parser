from django.http import JsonResponse
from django.views import View
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from car_adverts.models import Advert
from car_adverts.tasks import GetAdvertIds  
from car_adverts.serializers import AdvertSerializer


class LaunchTasks(View):
    def post(self, request, *args, **kwargs):
        GetAdvertIds().apply_async()
        return JsonResponse({"status": "ok", "message": "Task launched"})


class AdvertsView(viewsets.ModelViewSet):
    serializer_class = AdvertSerializer

    def get_queryset(self):
        return (
            Advert.objects
            .select_related("city")
            .prefetch_related("photos")
            .order_by("year")    
        )

    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
