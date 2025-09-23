from django.utils.dateparse import parse_date

from django.http import JsonResponse
from django.views import View

from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import mixins, viewsets

from car_adverts.models import Advert
from car_adverts.serializers import AdvertSerializer
from settings import celery_app
from common.filters import AdvertFilter
from common.pagination import AdvertPagination


class LaunchTasks(View):
    def post(self, request, *args, **kwargs):
        city_alias = request.POST.get("city_alias")
        parse_date_raw = request.POST.get("parse_date")

        if not city_alias or not parse_date_raw:
            return JsonResponse(
                {"error": "city_alias and parse_date are required"},
                status=400
            )

        parsed_date = parse_date(parse_date_raw)
        if not parsed_date:
            return JsonResponse({"error": "Bad date format"}, status=400)

        async_result = celery_app.send_task(
            "get-advert-ids", args=[parsed_date.isoformat(), city_alias]
        )

        return JsonResponse(
            {"status": "ok", "task_id": async_result.id, "message": "Task launched"},
            status=202
        )


class AdvertsView(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet
):
    serializer_class = AdvertSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_class = AdvertFilter
    pagination_class = AdvertPagination

    def get_queryset(self):
        return (
            Advert.objects
            .select_related("city")
            .prefetch_related("advert_images")
            .order_by("-publication_date", "-id")
        )

    def get_permissions(self):
        if self.action == "destroy":
            return [IsAdminUser()]
        return [perm() for perm in self.permission_classes]

