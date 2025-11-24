from django.shortcuts import render,HttpResponse
from .models import Contact_Master

# Create your views here.
def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    if request.method=="POST":
        name=request.POST["name"]
        email=request.POST["email"]
        subject=request.POST["subject"]
        message=request.POST["message"]
        ob=Contact_Master.objects.create(Name=name,Email=email,Subject=subject,Message=message)
        ob.save()
        return render(request,'contact.html',{'msg':'store succefully'})
    return render(request,'contact.html')
def faq(request):
    return render(request,'faq.html')
def gallary(request):
    return render(request,'gallary.html')
def signup(request):
    return render(request,'signup.html')
def learn(request):
    return render(request,'learn.html')


def addition(request):
    result=""
    if request.method=="POST":
        a=request.POST['fno']
        b=request.POST['sno']
        result=int(a)+int(b)
        # return render(request,"add.html",context={'output':result})
    return render(request,'add.html',context={'output':result})

def calculater(request):
    result=""
    if request.method=="POST":
        a=request.POST['fno']
        b=request.POST['sno']
        btn=request.POST['btn']
        if btn=="add":
            result=int(a)+int(b)
        elif btn=="sub":
            result=int(a)-int(b)
        elif btn=="mul":
            result=int(a)*int(b)
        elif btn=="div":
            result=int(a)//int(b)
        
        # return render(request,"add.html",context={'output':result})
    return render(request,'calculater.html',context={'output':result})
def index(request):
    return HttpResponse("<h1>Welcome to index page</h1>")