from django.db import models
from accounts.models import CustomUser


class Contrat(models.Model):
    assureur = models.ForeignKey(CustomUser, on_delete=models.PROTECT)
    lastname = models.CharField(max_length=100)
    firstName = models.CharField(max_length=200)
    contact = models.CharField(max_length=20)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
