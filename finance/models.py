from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Email(models.Model):
    STATUS_CHOICES = [
        ('sent', 'Envoyé'),
        ('draft', 'Brouillon'),
        ('trash', 'Corbeille'),
    ]
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_emails')
    to = models.EmailField()
    cc = models.EmailField(blank=True, null=True)
    bcc = models.EmailField(blank=True, null=True)
    subject = models.CharField(max_length=255)
    body = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='sent')
    is_starred = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
    def __str__(self):
        return f"{self.subject} - {self.sender.username}"