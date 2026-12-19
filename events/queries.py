from django.db.models import Q, F, Count
from .models import Event


# Events with price below $50 OR webdev category
cheap_or_webdev = Event.objects.filter(
    Q(price__lt=50) |
    Q(category__slug='webdev')
)


# Events where registered attendees exceed capacity
over_capacity = Event.objects.annotate(
    registered_attendees=Count('attendees')
).filter(
    registered_attendees__gt=F('max_capacity')
)