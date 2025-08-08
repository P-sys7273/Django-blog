from django.db import models

class BlogPost(models.Model):
    Title =models.CharField(max_length=100)
    content= models.CharField()
    published_date=models.DateTimeField(auto_now_add=100)

def __str__(self):
   return  self.title
