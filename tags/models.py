from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey

# Create your models here.


class Tag(models.Model):
    label = models.CharField(max_length=255)


class TaggedItem(models.Model):
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)
    context_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()  # the primaryId
    content_object = content_object = GenericForeignKey(
        'context_type', 'object_id')

    # we need a generic way to define an object since we want this stand-a-lone at the time of creation we don't know which type it should be
    # Type (product, video, article)
    # ID of the object
    # contenttypes is an installed app and we can use it to create generic relationships so we can have this app independent of the other one
