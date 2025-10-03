from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout 
from django.contrib import messages
from .models import Class
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404



# Create your views here.
def index(request):
    return render(request, 'index.html')

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    error = None

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username= username, password = password)

        if user is not None and user.is_superuser:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            error = "Invalid credientials or not authorized"
    return render(request, 'admin_login.html', locals()) 

def admin_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('admin-login')
    return render(request, 'admin_dashboard.html')

def admin_logout(request):
    logout(request)
    return redirect('admin-login')


@login_required 
def create_class(request):
    if request.method == 'POST':
        try:
            class_name = request.POST.get('classname')
            class_numeric = request.POST.get('classnumeric')
            section = request.POST.get('section')

            Class.objects.create(
                class_name=class_name,
                class_numeric=class_numeric,
                section=section)
            
            messages.success(request, "Class created successfully")
            return redirect('create_class')
        except Exception as e:
            messages.error(request, f"Something went wrong: {str(e)}")
            return redirect('create_class')
    return render(request, 'create_class.html')


@login_required 
def manage_classes(request):
    classes = Class.objects.all()
    return render(request, 'manage_classes.html', {'classes': classes}) 


@login_required 
def updation_date(request, class_id):
    class_obj = get_object_or_404(Class, id=class_id)   
    if request.method == 'POST':
        try:
            class_name = request.POST.get('classname')
            class_numeric = request.POST.get('classnumeric')
            section = request.POST.get('section')

            Class.objects.create(
                class_name=class_name,
                class_numeric=class_numeric,
                section=section,
                ) 
            class_obj.save()
            
            messages.success(request, "Class created successfully")
            return redirect('manage_classes')
        except Exception as e:
            messages.error(request, f"Something went wrong: {str(e)}")
            return redirect('create_classes')
    return render(request, 'updation_date.html', locals())


# @login_required 
# def change_password(request):
#     student = get_object_or_404(Student, id=stid)
#     results = Result.objects.filter(student=student).select_related('subject')4

#     if request.method == 'POST':
#         ids = request.POST.hetlist('id[]')
#         marks_list = request.POST.getlist('marks[]')
        
#         for i, id in range(len(ids)):
#             result_obj = get_object_or_404(Result, id=ids[i])
#             result_obj.marks = marks_list[i]
#             result_obj.save()
            
#             messages.success(request, "Result Updated successfully")
#             return redirect('manage_result')
#     return render(request, 'change_password.html', )

@login_required 
def change_password(request):
    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if not request.user.check_password(old_password):
            messages.error(request, "Old password is incorrect.")
        elif new_password != confirm_password:
            messages.error(request, "Passwords do not match.")
        else:
            request.user.set_password(new_password)
            request.user.save()
            messages.success(request, "Password changed successfully. Please login again.")
            return redirect('admin-login')

    return render(request, 'change_password.html')
