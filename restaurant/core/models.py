from django.db import models

# Create your models here.

class Category(models.Model):
    title=models.CharField(max_length=200)
    
    def __str__(self):
        return self.title
    
class Momo(models.Model):
    name=models.CharField(max_length=200)
    category=models.ForeignKey(Category, on_delete=models.CASCADE)
    price=models.DecimalField(max_digits=8,decimal_places=2)
    image=models.ImageField(upload_to="images")
    
    
class Contact(models.Model):
    name=models.CharField(max_length=50)
    phone=models.CharField(max_length=20)
    message=models.TextField()
    email=models.EmailField()
    
    
    

    