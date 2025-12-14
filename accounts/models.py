from django.db import models
from django.contrib.auth.models import User, Group
from django.db.models.signals import post_migrate
from django.dispatch import receiver


@receiver(post_migrate)
def create_default_groups(sender, **kwargs):
    if sender.name == 'accounts':
        Group.objects.get_or_create(name='Admin')
        Group.objects.get_or_create(name='Uploader')
        Group.objects.get_or_create(name='Viewer')
