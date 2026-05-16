from django.db import models

# Create your models here.
class git_hub_com(models.Model):
    project_link = models.CharField(max_length=999999)
    foto_urls = models.CharField(max_length=99999)
class foto_larni_saqlash(models.Model):
    foto1  = models.CharField(max_length=10000)
    foto2 = models.CharField(max_length=10000)
class foto_2_bolim(models.Model):
    foto1 = models.CharField(max_length=100)