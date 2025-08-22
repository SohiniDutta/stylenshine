"""
URL configuration for ecomproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from ecomapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index,name='home'),
    path('login', views.loginuser,name='login'),
    path('logout', views.logoutuser,name='logout'),
    path('about', views.about,name='about'),
    path('contact', views.contact.as_view(),name='contact'),
    path('cart', views.cartview,name='cart'),
    path('register', views.register,name='register'),
    path('updateCart', views.updateCart,name='updateCart'),
    path('addCart', views.addCart,name='addCart'),
    path('viewcart', views.viewCart,name='viewCart'),
    path('checkout', views.checkout,name='checkout'),
    path('createCheckoutSession', views.create_checkout_session,name='createCheckoutSession'),
    path('success', views.success,name='success'),
    path('cancel', views.cancel,name='cancel'),
   
]

#path('the name which will show in url', views-function, 'in html how to access the page using url')

if settings.DEBUG:
  urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)