from django.db import models

class Film(models.Model):
    title = models.CharField(max_length=100) # changed from titre
    director = models.CharField(max_length=100) # changed from realisateur
    description = models.TextField()
    release_date = models.DateField() # changed from date_sortie
    rating = models.IntegerField() # changed from note
    poster = models.ImageField(upload_to='posters/', blank=True, null=True) # changed from affiche
    def __str__(self):
        return self.title