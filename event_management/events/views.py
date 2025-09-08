from django.shortcuts import render

# Create your views here.
from django.utils import timezone
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy, reverse
from django.shortcuts import get_object_or_404, redirect
from .models import Event, Registration
from .forms import EventForm, EventSearchForm, RegistrationForm

class EventListView(ListView):
    model = Event
    template_name = "events/event_list.html"
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get("q")
        upcoming = self.request.GET.get("upcoming")
        now = timezone.now()
        if q:
            qs = qs.filter(title__icontains=q) | qs.filter(location__icontains=q)
        if upcoming == "upcoming":
            qs = qs.filter(date__gte=now).order_by("date")
        elif upcoming == "past":
            qs = qs.filter(date__lt=now).order_by("-date")
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["search_form"] = EventSearchForm(self.request.GET)
        return ctx


class EventDetailView(DetailView):
    model = Event
    template_name = "events/event_detail.html"


class EventCreateView(LoginRequiredMixin, CreateView):
    model = Event
    form_class = EventForm
    template_name = "events/event_form.html"

    def form_valid(self, form):
        form.instance.organizer = self.request.user
        return super().form_valid(form)


class EventUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Event
    form_class = EventForm
    template_name = "events/event_form.html"

    def test_func(self):
        event = self.get_object()
        return event.organizer == self.request.user


class EventDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Event
    template_name = "events/event_confirm_delete.html"
    success_url = reverse_lazy("event-list")

    def test_func(self):
        event = self.get_object()
        return event.organizer == self.request.user


# Simple registration view (POST)
from django.views import View
from django.contrib import messages
class RegisterEventView(LoginRequiredMixin, View):
    def post(self, request, pk):
        event = get_object_or_404(Event, pk=pk)
        reg, created = Registration.objects.get_or_create(event=event, user=request.user)
        if not created and reg.status == "cancelled":
            reg.status = "registered"
            reg.save()
            messages.success(request, "You have re-registered for the event.")
        elif created:
            messages.success(request, "Registration successful.")
        else:
            messages.info(request, "You are already registered.")
        return redirect(event.get_absolute_url() if hasattr(event, "get_absolute_url") else reverse("event-detail", kwargs={"pk": pk}))


class UnregisterEventView(LoginRequiredMixin, View):
    def post(self, request, pk):
        event = get_object_or_404(Event, pk=pk)
        try:
            reg = Registration.objects.get(event=event, user=request.user)
            reg.status = "cancelled"
            reg.save()
            messages.success(request, "You have cancelled your registration.")
        except Registration.DoesNotExist:
            messages.error(request, "No registration found.")
        return redirect(reverse("event-detail", kwargs={"pk": pk}))



