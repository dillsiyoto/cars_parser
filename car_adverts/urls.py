from django.urls import path, include
from rest_framework.routers import DefaultRouter
from car_adverts.views import AdvertsView, LaunchTasks

router = DefaultRouter()
router.register(r"adverts", AdvertsView, basename="adverts")

urlpatterns = [
    path("", include(router.urls)),
    path("adverts/launch/", LaunchTasks.as_view(), name="launch-adverts-task"),
]
