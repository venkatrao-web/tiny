from django.db import models

class Link(models.Model):
    code = models.CharField(max_length=8, unique=True)
    url = models.URLField()
    clicks = models.IntegerField(default=0)
    last_clicked = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code



