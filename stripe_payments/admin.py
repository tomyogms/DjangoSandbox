from django.contrib import admin
from .models import StripePayment


@admin.register(StripePayment)
class StripePaymentAdmin(admin.ModelAdmin):
	list_display = (
		"id",
		"amount",
		"currency",
		"status",
		"stripe_payment_intent_id",
		"created_at",
	)
	list_filter = ("status", "currency", "created_at")
	search_fields = ("stripe_payment_intent_id",)
	readonly_fields = ("id", "created_at")
	ordering = ("-created_at",)
