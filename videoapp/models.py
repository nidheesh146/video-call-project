from django.db import models

# Create your models here.
# filepath: /C:/Users/NIDHEESH/Desktop/Altos Work/videocallproject/videoapp/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)