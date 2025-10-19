# accounts/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # Added required fields
    bio = models.TextField(max_length=500, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    
    # Followers: A Many-to-Many field that references CustomUser itself.
    # symmetrical=False means if A follows B, B doesn't automatically follow A.
    followers = models.ManyToManyField(
        'self', 
        symmetrical=False, 
        related_name='following', 
        blank=True
    )
    
    def __str__(self):
        return self.username

# **Important:** After defining the model, run migrations:
# python manage.py makemigrations accounts
# python manage.py migrate