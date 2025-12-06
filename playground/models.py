from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.auth.models import User
# Create your models here.

# we can tell what user likes what object


class LikedItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    context_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()  # the primaryId
    content_object = content_object = GenericForeignKey(
        'context_type', 'object_id')
