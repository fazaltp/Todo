from django.shortcuts import render
from django.shortcuts import redirect
from .models import RegisterForm
# Create your views here.

def login_page(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        
        user = RegisterForm.objects.filter(name=username, password=password).first()

        if user:
            return redirect('todo_list')
        else:
            return render(request, 'login.html')
         
    return render(request,'login.html')



def register_user(request):
    if request.method == 'POST':
        name=request.POST['name']
        age=request.POST['age']
        place=request.POST['place']
        dob=request.POST['dob']
        email=request.POST['email']
        password=request.POST['password']
        confirm=request.POST['confirm_pass']

        #check
        if password != confirm:
            return render(request,'register.html',{'error': 'Password Do Not Match'})
        
        #save
        RegisterForm.objects.create(
            name=name,
            age=age,
            place=place,
            dob=dob,
            email=email,
            password=password
        )

        return redirect('/login/')
    
    return render(request,'register.html')



########## CRUD (ClassBased) ############

from django.views.generic import View,ListView,DetailView,CreateView,DeleteView,UpdateView
from django.urls import reverse_lazy
from .models import ToDo

class TodoList(ListView):
    model=ToDo
    template_name='todo_list.html'

class TodoCreate(CreateView):
    model=ToDo
    fields=['note']
    template_name='todo_create.html'
    success_url=reverse_lazy('todo_list')

class TodoUpdate(UpdateView):
    model=ToDo
    fields=['note','completed']
    template_name='todo_update.html'
    success_url=reverse_lazy('todo_list')

class TodoDelete(DeleteView):
    model=ToDo
    template_name='todo_delete.html'
    success_url=reverse_lazy('todo_list')
