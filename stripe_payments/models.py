import uuid
from django.db import models

# Create your models here.
class StripePayment(models.Model):
    id =models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, auto_created=True)
    amount = models.IntegerField(default=0, null=False)
    currency = models.CharField(max_length=3)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    stripe_payment_intent_id = models.CharField(max_length=255, unique=True, db_index=True)


