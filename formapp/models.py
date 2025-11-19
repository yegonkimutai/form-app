from django.db import models

# Create your models here.
class CustomerForm(models.Model):
    jingli = models.CharField(max_length=100) #manager
    kehu = models.CharField(max_length=100) #customer
    gonghao = models.CharField(max_length=100) #staff_id
    taocan = models.CharField(max_length=100) #package
    laiyuan = models.CharField(max_length=100) #source
    zhuka = models.CharField(max_length=100) #main_card
    yuyue = models.CharField(max_length=100) #appointment
    created_at = models.DateTimeField(auto_now_add=True)

class UploadedImage(models.Model):
    form = models.ForeignKey(CustomerForm, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='uploads/')
