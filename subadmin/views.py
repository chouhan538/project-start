from django.shortcuts import render,redirect
from .models import Employe,Product
from django.contrib.auth import get_user_model

user_mod = get_user_model()
# Create your views here.
def subdash(request):
    return render(request,"subadmin/dashboard1.html")

def emp(request):
    owner = request.session.get('us')
    own = user_mod.objects.get(username=owner)
    b=user_mod.objects.all()
    total_employe= Employe.objects.filter(owner=own)
    active_employe=Employe.objects.filter(status=True,owner=own)   
    inactive_employe=Employe.objects.filter(status=False,owner=own)
    if request.method == "POST":
        employe_name = request.POST.get("name")
        employe_designation = request.POST.get("designation")
        employe_email=request.POST.get("email")
        govt_id = request.POST.get("govt_id")
        age = request.POST.get("age")
        owner= request.session.get("us")
        own = user_mod.objects.get(username=owner)

        obj=Employe(employe_name=employe_name,employe_designation=employe_designation,govt_id=govt_id,age=age,owner=own, employe_email= employe_email)
        obj.save()


        return redirect("./emp")

    return render(
        request,
        "subadmin/employee.html",
        {"totalemploye": len(total_employe),
         "activeemploye": len(active_employe),
         "inactiveemploye":len(inactive_employe),
         "employees": total_employe,}
    )



def edit_emp(request):
    owner = request.session.get('us')
    print(owner)
    own = user_mod.objects.get(username=owner)
    total_employe= Employe.objects.filter(owner=own)

    if request.method == "POST":
        employe_name = request.POST.get("name")
        emp_id = request.POST.get("id")
        employe_designation = request.POST.get("designation")
        employe_email=request.POST.get("email")
        govt_id = request.POST.get("govt_id")
        age = request.POST.get("age")
        owner= request.session.get("us")
        own = user_mod.objects.get(username=owner)
        emp_mat = Employe.objects.get(Employe_id=emp_id,owner=own)

        emp_mat.employe_name = employe_name
        emp_mat.employe_designation = employe_designation
        emp_mat.employe_email = employe_email
        emp_mat.age = age
        emp_mat.govt_id = govt_id

        emp_mat.save()

        return redirect("./emp")

    return render(
        request,
        "subadmin/employee.html",
        {"employees": total_employe}
    )

def revenue(request):
    return render(request,"subadmin/auth/revenue.html")


def add_product(request):
    owner = request.session.get('us')
    own = user_mod.objects.get(username=owner)
    total_product = Product.objects.filter(owner=own)
    active_product=Product.objects.filter(status=True,owner=own)
    inactive_product=Product.objects.filter(status=False,owner=own)
    delete=Product.objects.filter(status="delete",owner=own)

    if request.method=="POST":
        prod_name = request.POST.get("name") 
        prod_price = request.POST.get("price")
        prod_quantity = request.POST.get("quantity")
        prod_status = request.POST.get("status")
        prod_obj = Product(owner=own,product_name=prod_name,price=prod_price,quantity=prod_quantity,status=prod_status)
        prod_obj.save() 
        return redirect("../sub/product")
    return render(request, 'subadmin/product.html', {
        "products": total_product,      
        "totalproduct": len(total_product),
        "activeproduct": len(active_product),
        "inactiveproduct": len(inactive_product),
        "deleteproduct": len(delete),
    })

def edit_status(request):
    if request.method == "POST":
        emp_id = request.POST.get("id")
        print(emp_id)
        emp = Employe.objects.get(Employe_id=emp_id)
        print(emp.status)

        if emp.status == "active":
            emp.status = "inactive"
        elif emp.status == "inactive":
            emp.status = "active"
        emp.save()

    return redirect("./emp") 