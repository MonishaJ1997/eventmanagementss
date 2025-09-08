from django import forms
from .models import Event, Registration

class EventSearchForm(forms.Form):
    q = forms.CharField(required=False, label="Keyword")
    upcoming = forms.ChoiceField(
        required=False,
        choices=[("", "All"), ("upcoming", "Upcoming"), ("past", "Past")],
    )

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["title", "date", "location", "image"]

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = []  # registration created from view — no direct fields required from user
