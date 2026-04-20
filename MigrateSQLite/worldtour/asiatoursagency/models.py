from django.db import models

# Create your models here.
class Tour(models.Model):
    # we need a origin country, wee need a destination,number of nights,and we nedd the price for thet tour
    origin_country=models.CharField(max_length=64)
    destination_country=models.CharField(max_length=64)
    number_of_nights=models.IntegerField()
    price=models.IntegerField()
