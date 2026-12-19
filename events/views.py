from rest_framework import viewsets, filters
from rest_framework.permissions import AllowAny
from django.db.models import Count, F

from .models import Category, Event
from .serializers import CategorySerializer, EventSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = ['title', 'location', 'category__name']
    ordering_fields = ['price', 'start_date', 'created_at']

    def get_queryset(self):
        queryset = Event.objects.active_events().annotate(
            registered_attendees=Count('attendees')
        )

        category = self.request.query_params.get('category')
        max_price = self.request.query_params.get('max_price')

        if category:
            queryset = queryset.filter(category__slug=category)

        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        return queryset

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)