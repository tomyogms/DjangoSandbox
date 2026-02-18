from . repository import StripeConnector, dbConnector  

class StripeService:

    def __init__(self):
        self.stripe_connector = StripeConnector()
        self.db_connector = dbConnector()

    def create_payment(self, amount, currency):
        # Create payment intent with Stripe
        payment_intent = self.stripe_connector.create_payment_intent(amount, currency)
        
        # Save payment details to the database
        payment_data = {
            'amount': amount,
            'currency': currency,
            'status': payment_intent['status'],
            'stripe_payment_intent_id': payment_intent['id']
        }
        saved_payment = self.db_connector.save_payment(payment_data)
        
        return saved_payment
    
    def get_payment(self, stripe_payment_intent_id):
        # Retrieve payment details from the database
        payment = self.db_connector.get_payment(stripe_payment_intent_id)
        return payment
    
    def get_all_payments(self):
        # Retrieve all payments from the database
        payments = self.db_connector.get_payments()
        return payments