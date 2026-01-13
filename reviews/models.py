from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from movies.models import Movie


class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="reviews")
    reviewer_name = models.CharField(max_length=100)
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        validators= [
            MinValueValidator(1.0),
            MaxValueValidator(10.0)
        ]
    )
    comment = models.TextField(blank=True)

    def __str__(self):
        return f"{self.movie.title} - {self.reviewer_name}"
