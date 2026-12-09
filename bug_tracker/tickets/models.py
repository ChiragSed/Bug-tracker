from django.db import models
from django.contrib.auth.models import User  # Import User model

class Ticket(models.Model):
    # Status choices
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'Being Fixed'),
        ('done', 'Done'),
    ]
    
    # Priority choices
    PRIORITY_CHOICES = [
        ('low', 'Low Priority'),
        ('medium', 'Medium Priority'),
        ('high', 'High Priority'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    
    # Track who created this ticket, with a default user ID (replace 1 with an existing User ID)
    created_by = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='tickets',
        default=1  # default user for existing rows
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']
