from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Cast(models.Model):
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        verbose_name_plural = "Cast Members"

    def __str__(self):
        return f"{self.name} ({self.role})" if self.role else self.name

class CommonInfo(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    release_date = models.DateField()
    categories = models.ManyToManyField(Category, related_name="%(class)s_categories")
    casts = models.ManyToManyField(Cast, related_name="%(class)s_casts")
    poster_image = models.ImageField(upload_to="posters/", blank=True, null=True)

    class Meta:
        abstract = True

class Movie(CommonInfo):
    duration_minutes = models.PositiveIntegerField(blank=True, null=True)

    def __str__(self):
        return self.title

class Series(CommonInfo):
    seasons_count = models.PositiveIntegerField(default=1)
    episodes_count = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name_plural = "Series"

    def __str__(self):
        return self.title
