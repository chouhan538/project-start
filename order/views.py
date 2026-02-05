from django.shortcuts import render, redirect
from .models import Order
from .models import Product




def order_list(request):
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='pending').count()
    delivered_orders = Order.objects.filter(status='delivered').count()
    cancelled_orders = Order.objects.filter(status='cancelled').count()
   

    return render(request, 'subadmin/order.html', {
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'delivered_orders': delivered_orders,
        'cancelled_orders': cancelled_orders,
    })


def product_list(request):
    a = Product.objects.all()
     
    return render(request,'subadmin/order.html')

    
#def product_list(request):
    #employe_id = request.session.get('employe_id')
    ##products = products.objects.get(employe_id=employe_id)
    #return render(request, 'subadmin/order.html', {'products': products})

    #return render(request, 'subadmin/order.html')

# views.py

#def users(request):
    #return render(request, 'subadmin/users.html')



