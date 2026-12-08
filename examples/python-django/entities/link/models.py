from django.db import models


class Link(models.Model):
    code = models.TextField(primary_key=True)
    url = models.TextField()
    clicks = models.IntegerField(default=0, db_default=0)

    class Meta:
        db_table = "links"
