from django.shortcuts import render,redirect
from Register.models import Register_Master

# Create your views here.
def viewdata(request):
    ob=Register_Master.objects.all()
    if request.method=="POST":
        email=request.POST["email"]
        btn=request .POST['btn']
        if btn=="Delete":
            ob=Register_Master.objects.get(Email=email).delete()
            return redirect('viewdata')
        if btn=="Edit":
            ob=Register_Master.objects.get(Email=email)
            return render(request,"edit.html")

    return render(request,"viewdata.html",{'data':ob})
def updatedata(request):
    if request.method=="POST":
        name=request.POST["name"]
        email=request.POST["email"]
        mobile=request.POST["mobile"]
        gender=request.POST["gender"]
        dob=request.POST["dob"]
        rolename=request.POST["role"]
        address=request.POST["adds"]
        status=request.POST["status"]
        ob=Register_Master.objects.filter(Email=email).update(Name=name,
                                                            Mobile=mobile,
                                                            Gender=gender,
                                                            DOB=dob,
                                                            Role_name=rolename,
                                                            Address=address,
                                                            status=status)




        return redirect('viewdata') 
    
    return render(request,"viewdata.html") 


def hr_dashboard(request):
    hname=request.session.get('name')
    ob=Register_Master.objects.filter(Role_name='employee')
    return render(request,"HR_dashboard.html",{'hrname':hname, 'edata':ob})
def admin_dashboard(request):
    aname=request.session.get('name')
    ob=Register_Master.objects.filter(Role_name='hr')
    ob1=Register_Master.objects.filter(Role_name='employee')
    return render(request,"admin_dashboard.html",{'adminname':aname, 'edata':ob1, 'hrdata':ob})
