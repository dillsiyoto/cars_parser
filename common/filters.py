import django_filters
from car_adverts.models import Advert


class AdvertFilter(django_filters.FilterSet):
    year_of_issue = django_filters.NumberFilter(field_name="year_of_issue")
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")

    class Meta:
        model = Advert
        fields = ["year_of_issue", "title"]
