from django.shortcuts import render,redirect
from .models import TaskModel
from django.db.models import Q
# Create your views here.
def home(request):
    
    data=TaskModel.objects.filter(is_delete= False,host=request.user)
    if request.method == 'GET':
        if 'q' in request.GET:
           q= request.GET['q']
           if q:
            if q.isdigit():  
                data = TaskModel.objects.filter(
                    Q(id=int(q)) |  
                    Q(number__icontains=int(q)),  
                    host=request.user,
                    is_delete=False)
            else:
             data = TaskModel.objects.filter(Q(title__icontains =q) & Q(host=request.user) & Q(is_delete =False) | Q(desc__icontains =q) & Q(host=request.user) & Q(is_delete =False))

    return render(request,'home.html',{'data':data},)
    
def add(request):
    if request.method == 'POST':
        title = request.POST['title']
        desc = request.POST['desc']
        number = request.POST['number']
        TaskModel.objects.create(
            title = title,
            desc = desc,
            number = number,
            host = request.user
        )
        return redirect('home')
    return render(request,'add.html')

def hdelete(request,pk):
    data = TaskModel.objects.get(id=pk)
    data.is_delete=True
    data.save()
    return redirect('home')

def trash(request):
    data = TaskModel.objects.filter(is_delete=True,host=request.user)
    
    return render(request,'trash.html',{'data':data})