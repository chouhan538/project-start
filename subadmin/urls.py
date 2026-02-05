from django.contrib import admin
from django.urls import path , include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("dash", views.subdash),
   # path("register2",views.register_emp),
    path("emp",views.emp),
    path("edit",views.edit_emp),
    path("revenue",views.revenue),
    path("product",views.add_product,name="add_product"),
    path("edit_status",views.edit_status),
    
    
   
    
]
    
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
