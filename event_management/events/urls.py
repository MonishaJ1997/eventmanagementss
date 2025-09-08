from django.urls import path
from .views import (
    EventListView, EventDetailView, EventCreateView, EventUpdateView, EventDeleteView,
    RegisterEventView, UnregisterEventView
)

urlpatterns = [
    path("", EventListView.as_view(), name="event-list"),
    path("events/<int:pk>/", EventDetailView.as_view(), name="event-detail"),
    path("events/create/", EventCreateView.as_view(), name="event-create"),
    path("events/<int:pk>/update/", EventUpdateView.as_view(), name="event-update"),
    path("events/<int:pk>/delete/", EventDeleteView.as_view(), name="event-delete"),
    path("events/<int:pk>/register/", RegisterEventView.as_view(), name="event-register"),
    path("events/<int:pk>/unregister/", UnregisterEventView.as_view(), name="event-unregister"),
]

