from django.db import models

class Markdown(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='markdown_files/')
    content = models.TextField(null=True, blank=True)
    errors = models.JSONField(null=True, blank=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return self.title
