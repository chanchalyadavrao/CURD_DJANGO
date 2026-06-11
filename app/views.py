from django.shortcuts import render,redirect
from .models import student

# Create your views here.
def index(request):
    return render(request,'app/index.html')

def form(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        contact=request.POST.get('contact')
        course=request.POST.get('course')
        age=request.POST.get('age')
        city=request.POST.get('city')
        data=student.objects.create(Name=name,Email=email,Contact=contact,Course=course,Age=age,City=city)
        data.save()
        return redirect('show')

    return render(request,'app/form.html')



def show(request):
    data=student.objects.all()
    return render(request,'app/show.html',{'key1':data})

def editpage(request,pk):
    data=student.objects.get(id=pk)
    return render(request,'app/update.html',{'key2':data})

def update(request,pk):
    udata=student.objects.get(id=pk)
    udata.Name=request.POST['name']
    udata.Email=request.POST['email']
    udata.Contact=request.POST['contact']
    udata.Course=request.POST['course']
    udata.Age=request.POST['age']
    udata.City=request.POST['city'] 
    udata.save()
    return redirect('show')

    return render(request,'app/update.html')

def deletepage(request,pk):
    data=student.objects.get(id=pk)
    data.delete()
    return redirect('show')
