from django.db import models

# Create your models here.
class Contact(models.Model):

    name = models.CharField(max_length=40)       # column: name (varchar(40))
    email = models.EmailField(max_length=40)     # column: email (varchar, validated as email)
    content = models.TextField(max_length=400)   # column: content (text)
    number = models.CharField(max_length=15)     # column: number (varchar(15))

    def __str__(self):
        return self.name
    
        
        