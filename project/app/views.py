from django.shortcuts import render 
from.models import Student

# Create your views here.
def form(req):
    return render(req,'form.html')

def f(req):
    if req.method=='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        c=req.POST.get('contact')
        i=req.FILES.get('image')
        v=req.FILES.get('video')
        print(n,e,c,i,v)
        Student.objects.create(name=n,email=e,contact=c,image=i,video=v)