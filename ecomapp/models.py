import string
from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import AbstractBaseUser


# Create your models here.
class customer(models.Model):
    first_name = models.CharField(max_length=256)
    last_name  = models.CharField(max_length=256)
    email      = models.CharField(max_length=256)
    phone      = models.CharField(max_length=20)
    dob        = models.CharField(max_length=256)
    address    = models.TextField(max_length=500)
    password   = models.CharField(max_length=256)
    last_login = models.DateTimeField(blank=True, null=True)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    @property
    def is_authenticated(self):
        # Example: return True if the object has an id (saved in DB)
        return True if self.pk else False

    def __str__(self):
        return self.first_name + " " + self.last_name

class contact(models.Model):
    name       = models.CharField(max_length=20)
    email      = models.EmailField(max_length=256)
    message    = models.TextField(max_length=500)

    def __str__(self):
        return self.name

class product(models.Model):
    name           = models.CharField(max_length=20)
    image          = models.ImageField(upload_to='uploads/',blank=True, null=True)
    price          = models.TextField(max_length=256)
    description    = models.TextField(max_length=500)

    def __str__(self):
        return self.name

class cart(models.Model):
    product              = models.ForeignKey(product,on_delete=models.CASCADE,blank=True,null=True)
    user                 = models.ForeignKey(customer,on_delete=models.CASCADE,blank=True,null=True)
    quantity             = models.PositiveIntegerField(default=1)
   

    def __str__(self):
        return 'cart'

    def total_price(self):
        return float(self.product.price) * float(self.quantity)

class order(models.Model):
    
    user                 = models.ForeignKey(customer,on_delete=models.CASCADE,blank=True,null=True)
    mainorderid          = models.TextField(max_length=256)
    transactionid        = models.TextField(max_length=256)
    productstotal        = models.TextField(max_length=256)
    qtytotal             = models.TextField(max_length=256)
    amttotal             = models.TextField(max_length=256)
    status               = models.TextField(max_length=256)
    paymentstatus        = models.TextField(max_length=256,default='Unpaid')

    def __str__(self):
        return self.mainorderid

class orderdetails(models.Model):
    user                 = models.ForeignKey(customer,on_delete=models.CASCADE,blank=True,null=True)
    order                = models.ForeignKey(order,on_delete=models.CASCADE,blank=True,null=True)
    mainorderid          = models.TextField(max_length=256)
    product_id           = models.TextField(max_length=256)
    qty                  = models.TextField(max_length=256)
    price                = models.TextField(max_length=256)
    subtotal             = models.TextField(max_length=256)

    def __str__(self):
        return self.mainorderid
    