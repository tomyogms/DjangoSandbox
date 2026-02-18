from django.shortcuts import render
from rest_framework.decorators import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from . service import StripeService

class StripePaymentView(APIView):
    permission_classes = [AllowAny]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.stripe_service = StripeService()

    def post(self, request):
        # Implement Stripe payment processing logic here
        amount = request.data.get('amount')
        currency = request.data.get('currency', 'usd')

        payment_intent = self.stripe_service.create_payment(amount=amount, currency=currency)         
        return Response({'message': 'Payment processed successfully', 'payment_data': payment_intent}, status=200)
    
    def get(self, request, id=None):
        # Implement logic to retrieve payment details by ID here
        if id:
            payment_data = self.stripe_service.get_payment(id)
            return Response({'message': f'Payment details for ID {id}', 'payment_data': payment_data}, status=200)
        else:
            payment_data = self.stripe_service.get_all_payments()
            return Response({'message': 'All payment details', 'payment_data': payment_data}, status=200)

        
    
