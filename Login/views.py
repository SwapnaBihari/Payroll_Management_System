from django.shortcuts import render,redirect
from Register.models import Register_Master

# Create your views here.
def login(request):
    if request.method=="POST":
       useremail=request.POST ['email']
       userpassword=request.POST ["pwd"]
       try:
        ob=Register_Master.objects.get(Email=useremail,Password=userpassword)
        request.session["name"]=ob.Name
        request.session["email"]=ob.Email
        request.session["role"]=ob.Role_name
        if ob.status==1:
            if ob.Role_name=="hr":
               return redirect("hr_dashboard")
            elif ob.Role_name=="admin": 
               return redirect("admin_dashboard")
            elif ob.Role_name=="employee":
                return redirect("employee_dashboard")
                
        else:
            return render(request,'login.html',{'errormsg':"waiting for admin conformation"})
       except Exception as e:
        return render (request,"login.html", {'errormsg':str(e) + 'Invalid'})
    
    return render(request,"login.html")

def logout_view(request):
    request.session.flush()
    return redirect('login')