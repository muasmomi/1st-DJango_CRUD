from django.db import models
from django.urls import reverse

# Create your models here. #blog
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse("post-detail", args=[str(self.id)]) #evry post has a unique id, so we can use that to create a URL for the post detail view.