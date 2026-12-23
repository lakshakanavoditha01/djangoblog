from django.db import models

<<<<<<< HEAD
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
=======
# Create your models here.
>>>>>>> a05a5c79aa06cde29b1914b33b8cbb7c3a77c1f0
