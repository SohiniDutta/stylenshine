from ecomapp.models import customer
from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.hashers import check_password

class CustomerBackend(BaseBackend):
    def authenticate(self,request,email=None,password=None,**kwargs):
        
        try:
            cust = customer.objects.get(email=email) 
        except customer.DoesNotExist:
            return None
        
        
        if cust.check_password(password):   
            return cust
        return None


    def get_user(self,user_id):
        try:
            cust = customer.objects.get(pk=user_id)
            return cust
        except customer.DoesNotExist:
            return None

    
