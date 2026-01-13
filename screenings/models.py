from django.db import models
from movies.models import Movie


class Country(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class City(models.Model):
    name = models.CharField(max_length=100)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name="cities")

    def __str__(self):
        return f"{self.name}, {self.country.name}"


class Cinema(models.Model):
    name = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name="city_cinemas")
    address = models.CharField(max_length=200, blank=True)
    movies = models.ManyToManyField(Movie, related_name="movies_cinemas", blank=True)

    def __str__(self):
        return f"{self.name} ({self.city.name})"


class Screening(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="movie_screenings")
    cinema = models.ForeignKey(Cinema, on_delete=models.CASCADE, related_name="cinema_screenings")
    date = models.DateField()
    time = models.TimeField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.movie.title} at {self.cinema.name} on {self.date} {self.time}"
