from django.db import models

# Create your models here.

from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)

    description = models.TextField()

    technology = models.CharField(max_length=200)

    image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True
    )

    github_link = models.URLField(blank=True)

    project_link = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
