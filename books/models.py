from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Book(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    customer_review_rank = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(10)]
    )
    author = models.CharField(max_length=50)

    def __str__(self):
        return self.title