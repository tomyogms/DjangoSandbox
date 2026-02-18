import os
import stripe
from . models import StripePayment

class StripeConnector:
    def __init__(self):
        stripe.api_key = os.getenv("STRIPE_KEY")
        
    def create_payment_intent(self, amount, currency):
        payment_intent = stripe.PaymentIntent.create(amount=amount, currency=currency)
        return payment_intent



class dbConnector:
    def __init__(self):
        pass

    def save_payment(self, payment_data):
        PI = StripePayment.objects.create(amount=payment_data['amount'], currency=payment_data['currency'], status=payment_data['status'], stripe_payment_intent_id=payment_data['stripe_payment_intent_id'])
        payment_intent = { "id": PI.stripe_payment_intent_id, "amount": PI.amount, "currency": PI.currency, "status": PI.status }
        return payment_intent

    def get_payment(self, stripe_payment_intent_id):
        # Implement logic to retrieve payment data from the database
            PI = StripePayment.objects.get(stripe_payment_intent_id=stripe_payment_intent_id)
            stripe_payment_intent_id = { "id": PI.stripe_payment_intent_id, "amount": PI.amount, "currency": PI.currency, "status": PI.status }  
            return stripe_payment_intent_id
    
    def get_payments(self):
        payments = StripePayment.objects.all()
        payment_list = []
        for payment in payments:
            payment_list.append({ "id": payment.stripe_payment_intent_id, "amount": payment.amount, "currency": payment.currency, "status": payment.status })
        return payment_list
    