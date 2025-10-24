from django.shortcuts import render , redirect
from .models import *
from django.contrib.auth import authenticate ,login ,logout
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required(login_url='login_page')
def index(request):
    if request.method == "POST":
        task = request.POST.get('task')
        status = "Pending"
        taskdetail = Todo.objects.create(task=task , status=status , user=request.user)
    taskprint = Todo.objects.filter(user=request.user)
    task_count = Todo.objects.filter(user=request.user).count()
    return render(request,'index.html',locals())


def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            return redirect('login_page')
        user = authenticate(username=username,password=password)

        if user  is None:
            return redirect('login_page')
        
        else:
            login(request,user)
            return redirect('index')


    return render(request,'login.html')


def signup(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.create(first_name=first_name,username=username)
        user.set_password(password)
        user.save()
    return render(request,'signup.html')

def status(request,id):
    task = Todo.objects.get(id=id)
    task.status = "Completed"
    task.save()
    return redirect('index')

def delete(request,id):
    task = Todo.objects.get(id=id)
    task.delete()
    return redirect('index')

def clear_all(request):
    clear = Todo.objects.filter(user=request.user)
    clear.delete()
    return redirect('index')

def Log_out(request):
    logout(request)
    return redirect('login_page')
