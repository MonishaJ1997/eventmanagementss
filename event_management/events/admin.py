from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Event, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "organizer", "location")
    list_filter = ("date", "organizer")
    search_fields = ("title", "location", "organizer__username")
    ordering = ("-date",)

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("event", "user", "status", "registered_at")
    list_filter = ("status", "registered_at")
    search_fields = ("event__title", "user__username")


