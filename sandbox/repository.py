from .models import Customer

class CustomerRepository:

    def get_all_customers(self):
        customer_dict = []
        customers = Customer.objects.all()
        for customer in customers:
            customer_dict.append({
                'id': customer.id,
                'name': customer.name,
                'email': customer.email
            })
        return customer_dict


    def get_customer_by_id(self, customer_id):
        customer = Customer.objects.filter(id=customer_id)
        if customer.exists():
            customer = customer.first()
            print("DEBUG customer:", customer)
            return {
                'id': customer.id,
                'name': customer.name,
                'email': customer.email
            } 
        return None


    def create_customer(self, name, email):
        customer = Customer(name=name, email=email)
        customer.save()
        return customer