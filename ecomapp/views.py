from django.db.models import OrderBy
from django.shortcuts import render
from django.urls import reverse_lazy
from ecomapp.models import customer,contact,product,cart,order,orderdetails
from ecomapp.forms import contactform,customerform
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.views.generic import CreateView
from django.contrib.auth.hashers import make_password
from django.shortcuts import get_object_or_404,redirect
from django.http import JsonResponse
import stripe
from django.views.decorators.csrf import csrf_exempt
import os
from dotenv import load_dotenv

load_dotenv()
STRIPE_API_KEY = os.getenv("STRIPE_API_KEY")
STRIPE_PUBLISHABLE_KEY = os.getenv("STRIPE_PUBLISHABLE_KEY")


# Create your views here.
def index(request):
    products = product.objects.all().order_by('name') 
    return render(request,'index.html',{'products':products})


def loginuser(request):
    if request.method == 'POST':
        email    = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request,email=email,password=password)
        if user != None:
            login(request,user)
            return render(request,'index.html')
        else:
            messages.error(request,'Invalid Login')
          
   
    return render(request,'login.html')


def logoutuser(request):
    logout(request)
    return render(request,'index.html') 

def about(request):
    return render(request,'about.html')



def cartview(request):
    return render(request,'cart.html')

def register(request):
    form = customerform()
    if request.method == 'POST':
        form = customerform(request.POST)
        if form.is_valid():
            cust = form.save(commit=False)
            cust.password = make_password(form.cleaned_data['password'])
            cust.save()
            messages.success(request, "Registration Successful!")
            return render(request,'login.html')
        else:
            messages.error(request, "Form data is not valid")

           
    return render(request,'register.html',{'form':form})



def addCart(request):
        product_id = request.POST.get('product_id')
        quantity   = request.POST.get('quantity')
        user_id    = request.user.id
      
        cartdet,create=cart.objects.get_or_create(product_id=product_id,user_id=user_id)
    
        if create:
            #messages.success(request, "Item Added To Cart")
            data = {'message':"Item Added To Cart",'status':'200'}
        else:
            cartdet.quantity += 1
            cartdet.save()
            #messages.success(request, "Item Added To Cart")
            data = {'message':"Item Added To Cart",'status':'200'}

        return JsonResponse(data)
        
        

def updateCart(request):
        product_id = request.POST.get('product_id')
        quantity   = request.POST.get('quantity')
        user_id    = request.user.id
        type       = request.POST.get('type') 

        cartdet = get_object_or_404(cart,product_id=product_id,user_id=user_id)

        if type == 'add':
            cartdet.quantity += 1
            cartdet.save()
            #messages.success(request, "Item Added To Cart")
            data = {'message':"Item Added To Cart",'status':'200'}
        elif type == 'remove':
            if cartdet.quantity > 1:
                cartdet.quantity -= 1
                cartdet.save()
            else:
                cartdet.delete()
            #messages.success(request, "Item Removed From Cart")
            data = {'message':"Item Removed From Cart",'status':'200'}
        return JsonResponse(data)

def viewCart(request):
    
    cart_list = cart.objects.filter(user_id=request.user.id)
    total     = sum(item.total_price() for item in cart_list)
    return render(request, 'cart.html', {'cart_items': cart_list, 'total': total})


def checkout(request):
    cart_list = cart.objects.filter(user_id=request.user.id)
    total     = sum(item.total_price() for item in cart_list)
  
    return render(request,'checkout.html',{'cart_items': cart_list, 'total': total,'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY})

   
class contact(CreateView):
    model  = contact
    form_class = contactform
    template_name = "contact_form.html" # if no templates folder in app(ecomapp) ecomapp/templates/ecomapp/contact_form.html....
                                        # if there then then no need to write template_name
    success_url = reverse_lazy('home')
    
    def form_valid(self, form):
        messages.success(self.request, "Your message has been sent successfully!")
        return super().form_valid(form) #default form_valid is execcuted after the custom one

    def form_invalid(self, form):
        messages.error(self.request, "Please correct the errors below.")
        return super().form_invalid(form)





stripe.api_key =  STRIPE_API_KEY

@csrf_exempt
def create_checkout_session(request):
    cart_list = cart.objects.filter(user_id=request.user.id)
    total     = sum(item.total_price() for item in cart_list)
    line_items = []
    for items in cart_list:
        price = int(items.product.price)*int(100)
        line_items.append({
            "price_data": {
                "currency": "inr",
                "product_data": {
                    "name": items.product.name,
                },
                "unit_amount": price,  # price in paise
            },
            "quantity": items.quantity,
        })
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=line_items,
            mode='payment',
            success_url="http://127.0.0.1:8000/success?session_id={CHECKOUT_SESSION_ID}",
            cancel_url="http://127.0.0.1:8000/cancel",
        )
        return JsonResponse({'id': session.id})
    except Exception as e:
        return JsonResponse({"error": str(e)})




def success(request):
    session_id = request.GET.get('session_id')  # Stripe appends this to URL
    if session_id:
        session = stripe.checkout.Session.retrieve(session_id)
        payment_status = session.payment_status
        payment_intent_id = session.payment_intent
        if payment_status == "paid":
            orderid = f'ORD-{payment_intent_id}'
            cart_list = cart.objects.filter(user_id=request.user.id)
            totalAmt = 0;
            totalQty = 0;
            totalPro = 0;
            for item in cart_list:
                amt = float(item.product.price) * float(item.quantity)
                totalAmt += amt
                totalQty += float(item.quantity)
                totalPro  = totalPro + 1
                orderdetails.objects.create(user_id=request.user.id,mainorderid=orderid,product_id=item.product_id,qty=item.quantity,price=item.product.price,subtotal=amt)
            orderMain = order.objects.create(user_id=request.user.id,mainorderid=orderid,transactionid=payment_intent_id,productstotal=totalPro,qtytotal=totalQty,amttotal=totalAmt,status='Placed',paymentstatus='Paid')
            orderdetails.objects.filter(mainorderid=orderid).update(order_id=orderMain.id)
            
            cart_list.delete() 
    
        return render(request, "success.html")
    else:
        return render(request,'cancel.html')

def cancel(request):
    return render(request,'cancel.html')