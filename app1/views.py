from django.shortcuts import render,redirect # type: ignore
from django.http import HttpResponse # type: ignore
from .models import Person
from .forms import Personform

# Create your views here.
def home(request):
    name="salwa"
    return render(request,'landingpage.html',context={'n':name})

def index(request):
    return HttpResponse("welcome to avodha")

def data(request):
    type="python"
    return render(request,'new.html',context={'t':type})

def list_persons(request):
    persons=Person.objects.all()
    return render(request,'list_person.html',{'lists':persons} )

def delete_person(request,person_id):
    person=Person.objects.get(id=person_id)
    if request.method == "POST":
        person.delete()
        return redirect('view_persons') 
    

    return render(request,'delete_person.html',{'person':person})


def create_person(request):
    form=Personform()
    if request.method == "POST":
        form = Personform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_persons')
    return render(request,'create_student.html',{'form':form})

def update_person(request,id):
    person_object=Person.objects.get(id=id)
    form=Personform(instance=person_object)
    if request.method == "POST":
        form=Personform(request.POST,instance=person_object)
        if form.is_valid():
            form.save()
            return redirect('view_persons')

    return render(request,'update_person.html',{'form':form})
