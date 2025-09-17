from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # extend later (phone, avatar, bio)
    pass
