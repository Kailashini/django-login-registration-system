from django.shortcuts import render
from .models import detail
# Create your views here.
def home(request):
    return render(request,'home.html')

def data(request):
    data=detail.objects.all()
    dict={'data':data}
    if request.method =="POST":
        name=request.POST['name']
        city=request.POST['city']
        img=request.FILES['img']
        detail.objects.create(name=name,city=city,img=img)

    return render(request,'data.html',dict)
    

