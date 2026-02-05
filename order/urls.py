from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list),
    path('sub/order/products', views.product_list, name='product_list'),
    

]



