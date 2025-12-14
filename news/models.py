from django.db import models
from django.contrib.auth.models import User


class State(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class District(models.Model):
    name = models.CharField(max_length=100)
    state = models.ForeignKey(State, on_delete=models.CASCADE, related_name='districts')
    
    class Meta:
        ordering = ['name']
        unique_together = ['name', 'state']
    
    def __str__(self):
        return f"{self.name}, {self.state.name}"


class News(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    state = models.ForeignKey(State, on_delete=models.CASCADE, related_name='news')
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='news')
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='news')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'News'
    
    def __str__(self):
        return self.title
    
    def get_uploader_name(self):
        if self.uploaded_by.first_name or self.uploaded_by.last_name:
            return f"{self.uploaded_by.first_name} {self.uploaded_by.last_name}".strip()
        return self.uploaded_by.username
