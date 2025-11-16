from django.shortcuts import render,redirect
from todo_app.forms import TaskForm
from todo_app.models import Task
from django.views import View


class TaskCreateView(View):
    def get(self,request):
        tasks=Task.objects.all()
        form_instance=TaskForm()
        context={
            'tasks':tasks,
            'form':form_instance,
        }
        return render(request,'task_list.html',context)
    def post(self,request):
        form_instance=TaskForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('tasklist')
        else:
            tasks=Task.objects.all()
            context={
                'tasks':tasks,
                'form':form_instance,
            }
            return render(request,'task_list.html',context)

class EditView(View):
    def post(self,request,i):
        b=Task.objects.get(id=i)
        form_instance=TaskForm(request.POST,instance=b)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('tasklist')
    def get(self,request,i):
         b=Task.objects.get(id=i)
         form_instance=TaskForm(instance=b)
         context={'form':form_instance}
         return  render(request,'edit.html',context)
class  DeleteView(View):
    def get(self,request,i):

       b=Task.objects.get(id=i)
       b.delete()
       return redirect('tasklist')

