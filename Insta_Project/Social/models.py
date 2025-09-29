from django.db import models

# Create your models here.
class InstagramPost(models.Model):
    caption = models.CharField(max_length=2200)
    image_url = models.ImageField(upload_to="uploads/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Post {self.id} - {self.caption[:30]}..."