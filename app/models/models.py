from enum import Enum
from tortoise import fields
from tortoise.models import Model

class User(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=255)
    email = fields.CharField(max_length=255, unique=True)
    google_id = fields.CharField(max_length=255, unique=True, null=True)
    picture = fields.CharField(max_length=255, null=True)
    password = fields.CharField(max_length=255, null=True)
    is_active = fields.BooleanField(default=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    class Meta:
        table = "user"
        ordering = ["-created_at"]

class SubscriptionType(Enum):
    NETFLIX = "NETFLIX"
    AMAZON_PRIME = "AMAZON_PRIME"
    APPLE_TV_PLUS = "APPLE_TV_PLUS"
    JIO_HOTSTAR = "JIO_HOTSTAR"
    ZEE5 = "ZEE5"
    SPOTIFY = "SPOTIFY"
    YOUTUBE_MUSIC = "YOUTUBE_MUSIC"
    YOUTUBE_PREMIUM = "YOUTUBE_PREMIUM"

class Subscriptionreminder(Model):
    id = fields.IntField(pk=True)
    type = fields.CharEnumField(SubscriptionType)
    user_id = fields.ForeignKeyField("models.User", related_name="subscription_reminders")
    subscription_name = fields.CharField(max_length=255)
    subscription_amount = fields.FloatField()
    subscription_start_date = fields.DateField()
    subscription_end_date = fields.DateField()
    subscription_reminder_before_days = fields.IntField()
    created_at = fields.DatetimeField(auto_now_add=True)
    is_active = fields.BooleanField(default=True)
    is_whatsapp_reminder = fields.BooleanField(default=False)
    is_email_reminder = fields.BooleanField(default=False)

    class Meta:
        table = "subscription_reminder"
        ordering = ["-created_at"]
