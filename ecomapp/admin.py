from django.contrib import admin
from ecomapp.models import customer,contact,product,cart,order,orderdetails

# Register your models here.
admin.site.register(customer)
admin.site.register(contact)
admin.site.register(product)
admin.site.register(cart)
admin.site.register(order)
admin.site.register(orderdetails)