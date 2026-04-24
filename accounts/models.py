from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # იმეილი ხდება მთავარი ველი
    email = models.EmailField(unique=True, verbose_name="ელ. ფოსტა")
    
    # დამატებითი ველები
    phone_number = models.CharField(max_length=15, blank=True, null=True, verbose_name="ტელეფონის ნომერი")
    address = models.TextField(blank=True, null=True, verbose_name="მისამართი")

    # ვუთითებთ ჯანგოს, რომ ავტორიზაციისთვის გამოიყენოს იმეილი
    USERNAME_FIELD = 'email'
    
    # username მაინც საჭიროა ბაზისთვის, მაგრამ სავალდებულო აღარ იქნება ლოგინისას
    REQUIRED_FIELDS = ['username'] 

    def __str__(self):
        return self.email