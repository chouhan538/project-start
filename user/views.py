from django.shortcuts import render,redirect
from django.contrib.auth.hashers import make_password
from django.contrib.auth import get_user_model,authenticate
from datetime import datetime,timedelta
from random import random, randint

user_data = get_user_model()


# Create your views here.
def regist(request):
    if request.method == "POST":
        username  = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirmpassword = request.POST.get("cpass")
        message = {"pass":"Password and Confirmpassword Didn't Matched"}
        message1 = {"pass1":"User Name Already Exists"}
        message2 = {"pass2":"Email Already Exists"}
        userr = []
        em = []
        a = user_data.objects.all()
        try:
            #print("hello")
            b=user_data.objects.get(username=username,email=email)
            print(b)
            if b.is_active==False:
                b.is_active=True
                b.save()
                return redirect("./home")
        except:
            for i in a:
                userr.append(i.username)
                em.append(i.email)

            if username in userr:
                return render(request,"userpages/register.html",message1)
            elif email in em:
                return render(request,"userpages/register.html",message2)   
            elif password==confirmpassword:
                otp = randint(1000, 9999)
                obj = user_data(username=username,email=email,
                            password=make_password(password),
                            otp=otp)
                obj.save()
                request.session["ema"]=email

                print("otp",otp)
                return redirect("./otp")
            else:
                return render(request,"userpages/register.html")
    return render(request,"userpages/register.html")

def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        message3 = {"pass3":" Incorrect Username and Password "}
        message4={"pass4":" your account is deleted,please register again"}
        
        
        a=user_data.objects.get(username=username)
        
        if a.is_active==True:
            ob = authenticate(username=username,password=password)
            if ob is not None:

                if a.role=="admin":
                    a.islogin=True
                    a.save()
                    request.session["us"] = username
                    return redirect("./my")
                elif a.role=="user":
                    a.islogin=True
                    a.save()
                    request.session["us"]=username
                    return redirect("./home")
                elif a.role=="subadmin":
                    a.islogin=True
                    a.save()
                    request.session["us"]=username
                    return redirect("./sub/dash")
                else:   
                    return render(request,"userpages/login.html",message3)
        else:
            
            return render(request,"userpages/login.html",message4)
    return render(request,"userpages/login.html")

def home(request):
    try:
        usr = request.session.get("us")
        detail = user_data.objects.get(username=usr)
        em = detail.email
        pas = detail.password
        return render(request,"userpages/home.html",{"username":usr,"email":em,"password":pas})
    except:
        return redirect("./home")

def forget(request):
    if request.method == "POST":
        email = request.POST.get("em")
        ob = user_data.objects.all()
        #print(email)
        em =[i.email for i in ob]
        if email in em:
            request.session["email"]=email
            return redirect("./reset")
        else:
            return render(request,"userpages/forget.html",{"message":"Email Dose Not Exists"})
    return render(request,"userpages/forget.html")

def reset(request):
    if request.method == "POST":
        em = request.session.get("email")
        new = request.POST.get("new")
        confirm = request.POST.get("cpass")
        if new==confirm:
            obj = user_data.objects.get(email=em)
            obj.password=make_password(new)
            obj.save()
            return redirect("./login")
        else:
            return render(request,"userpages/reset.html",{"mes":"New and Confirm Didn't Matched"})
    return render(request,"userpages/reset.html")

def logout(request):
   try:
       
        del request.session["us"]
        return redirect("./login")
   except:
        return redirect("./login") 

def web(request):
    return render(request,"userpages/web.html")

    
def mypage(request):
    b = user_data.objects.all()
    verified_user=user_data.objects.filter(verified=True)
    unverified_user=user_data.objects.filter(verified=False)
    now = datetime.today()
    dt = []
    for j in b:
        dt.append(j.date_joined.month)
    time_24_hours_ago = now - timedelta(hours=24)
    
    jul=[]
    aug = []
    sept = []
    oct = []
    nov = []
    dec = []
    for i in dt:
        if i==7:
            jul.append(i)
        elif i==8:
            aug.append(i)
        elif i==9:
            sept.append(i)
        elif i==10:
            oct.append(i)
        elif i==11:
            nov.append(i)
        elif i==12:
            dec.append(i)
    month =[]
    month.append(len(jul))
    month.append(len(aug))
    month.append(len(sept))
    month.append(len(oct))
    month.append(len(nov))
    month.append(len(dec))

    #print(month)
    tim = []

    for i in b:
        tim.append(i.date_joined)
    new=[]
    #print(tim)

    for i in tim:
        # p rint(type(i))
        #print(datetime.timestamp(i))
        if datetime.timestamp(i)>datetime.timestamp(time_24_hours_ago):
            new.append(i)
    
    return render(request,"home/index.html",{"totaluser":len(b),
                                             "newuser":len(new),
                                             "verifyuser":len(verified_user),
                                             "unverfieduser":len(unverified_user),
                                             "month":month,"label":["July","Aug","Sept","Oct","Nov","Dec"]})
def otp(request):
    ema=request.session.get("ema")
    d = user_data.objects.get(email=ema)
    
    if request.method=="POST":
        ot = request.POST.get("otp")
        
        if int(ot) == int(d.otp):
            d.verified=True
            d.save()
            
            return redirect("./login")
        else:
              
            return redirect("./otp")
    return render(request,"userpages/verifieduser.html")




def usersdetails(request):
    users = user_data.objects.all().order_by('-date_joined')

    active_users = user_data.objects.filter(verified=True)
    inactive_users = user_data.objects.filter(verified=False)

    # counts (numbers only)
    active_count = active_users.count()
    inactive_count = inactive_users.count()
    login_user=user_data.objects.filter(islogin=True)
    logout_user=user_data.objects.filter(islogin=False)

   

    return render(
        request,
        "home/usersdata.html",
        {
            'users': users,
            'active_users': active_users,
            'inactive_users': inactive_users,
            'active_count': active_count,
            'inactive_count': inactive_count,
            'login': len(login_user),
            'logout': len(logout_user),
        }
    )
def profile(request):
    return render(request,"home/profile.html")
def delete(request):
    usr=request.session.get("us")
    detail = user_data.objects.get(username=usr)
    
    if detail.is_active==True:
        detail.is_active=False
        detail.save()
        return redirect("./login")

    
    return render(request,"userpages/home.html")