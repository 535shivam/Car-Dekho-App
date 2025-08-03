from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.

def alphnumeric(value):
    if not str (value).isalnum():
        raise ValidationError("Only alphanumeric character is allowed.")
        return value


#  showroom model
class showroomListData(models.Model):
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=50)
    website = models.URLField(max_length=50)

    def __str__(self):
        return self.name



# car model
class CarListData(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=200)
    active = models.BooleanField(default=False)
    chessiNumber = models.CharField(max_length=100 , blank=True,null=True,validators=[alphnumeric])
    price = models.DecimalField(max_digits=9,decimal_places=2,null=True,blank=True)
    showroom = models.ForeignKey(showroomListData,on_delete=models.CASCADE,related_name='Showroom',null=True)


    def __str__(self):
        return self.name