from django.http import JsonResponse
from rest_framework.decorators import api_view, APIView, permission_classes
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from .repository import CustomerRepository
from .serializers import CustomerSerializer, CustomerDetailSerializer


# method-based view
@api_view(['GET'])
def status(request):
    return JsonResponse({'status': 'up'})


@api_view(['POST'])
@permission_classes([AllowAny])
def obtain_auth_token(request):
    """Get authentication token with username and password"""
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({'token': token.key}, status=200)
    return Response({'error': 'Invalid credentials'}, status=401)


#class-based view
class Customers(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk=None):
        if pk:
            customer = CustomerRepository().get_customer_by_id(pk)
            if customer:
                serializer = CustomerDetailSerializer(customer)
                return Response(serializer.data, status=200)
            else:
                return Response({'error': 'Customer not found'}, status=404)
        
        customers = CustomerRepository().get_all_customers()
        serializer = CustomerDetailSerializer(customers, many=True)
        return Response({'customers': serializer.data}, status=200)

    def post(self, request):
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            name = serializer.validated_data.get('name')
            email = serializer.validated_data.get('email')
            CustomerRepository().create_customer(name, email)
            return Response({'message': 'Customer created'}, status=201)
        return Response(serializer.errors, status=400)

    

    