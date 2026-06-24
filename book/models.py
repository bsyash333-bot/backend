from django.db import models
from author.models import author

class book(models.Model):
    author=models.ForeignKey(author,on_delete=models.CASCADE,related_name="book")
    price=models.DecimalField(max_digits=5, decimal_places=2)
    published_date=models.DateField()
    tittle=models.CharField(max_length=150)
    category=models.CharField(max_length=150)

    def __str__(self):
        return self.tittle
    
     
