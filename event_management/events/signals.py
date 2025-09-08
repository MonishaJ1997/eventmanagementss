from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Registration

@receiver(post_save, sender=Registration)
def notify_on_registration(sender, instance, created, **kwargs):
    if created and instance.status == "registered":
        subject = f"Registration confirmed: {instance.event.title}"
        message = (
            f"Hi {instance.user.username},\n\n"
            f"You are registered for '{instance.event.title}' on {instance.event.date}.\n"
            f"Location: {instance.event.location}\n\n"
            "See you there!"
        )
        send_mail(subject, message, None, [instance.user.email])
