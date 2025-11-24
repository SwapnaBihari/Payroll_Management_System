from django.shortcuts import render
from .models import Register_Master

# Create your views here.
def profile(request):
    email=request.session.get('email')
    ob=Register_Master.objects.get(Email=email)
    
    return render(request,'profile.html',{'data':ob})
def register(request):
    if request.method=="POST":
        username=request.POST["name"]
        useremail=request.POST["email"]
        userpwd=request.POST["pwd"]
        usermobile=request.POST["mobile"]
        usergender=request.POST["gender"]
        userdob=request.POST["dob"]
        useraddress=request.POST["adds"]
        userrole=request.POST["role"]
        ob=Register_Master.objects.create(Name=username,Email=useremail,Password=userpwd,Mobile=usermobile,Gender=usergender,
                                            DOB=userdob,Address=useraddress,Role_name=userrole)
        
        ob.save()
        return render(request,"register.html",{'msg':"Register Successfull"})

    return render(request,"register.html")