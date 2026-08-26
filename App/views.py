from django.shortcuts import render,redirect
from django.contrib import messages
from .models import Student
from django.http import JsonResponse

# Home
def home(request):
    return render(request,'home.html')

# dashboard View
def dashboard(request):
    students = Student.objects.values_list('name',flat=True)
    convert_tuple = tuple([student.lower() for student in students])
    print(convert_tuple)
    return render(request,'dashboard.html')

# Add student View
def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        department = request.POST.get('department')
        
        # name Validation
        if not str(name).strip():
            return JsonResponse({'message':'Name is required'},status=400)
        
        # age validation
        if len(str(age).strip()) > 3 or len(str(age).strip())<0:
            return JsonResponse({'message':'age  required'},status=400)
        
        #email Validation
        if not str(email).strip():
            messages.error(request,'Email is required')
            return redirect('dashboard')
        
        
        # department Validation
        if not str(department).strip():
            messages.error(request,'Department is required')
            return redirect('dashboard')
        
        Student.objects.create(name=name,age=age,email=email,department=department)
        messages.success(request,'Student Added Sucessfully')
        return JsonResponse({'messages':'Student Added Sucessfully'})
    return JsonResponse({'messages':'Invalid POST method'},status=403)


# Get Students View
def get_students(request):
    students = Student.objects.all()
    data = []
    for student in students:
        data.append({
            'id':student.id,
            'name':student.name,
            'age':student.age,
            'email':student.email,
            'department':student.department
        })
    return JsonResponse({'students':data})

# Delete Student View
def delete_student(request):

    if request.method == 'POST':

        student_id = request.POST.get('id')

        student = Student.objects.get(id=student_id)

        student.delete()
        
        messages.success(request,'Student Deleted Sucessfully')

        return JsonResponse({
            'message': 'Student deleted successfully'
        })

    return JsonResponse({
        'message': 'Invalid request'
    }, status=400)
    

# Update Student View    
def update_student(request):

    if request.method == 'POST':

        student_id = request.POST.get('id')

        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        department = request.POST.get('department')

        student = Student.objects.get(id=student_id)

        student.name = name
        student.age = age
        student.email = email
        student.department = department

        student.save()
        
        messages.success(request,'Student Updated Sucessfully')

        return JsonResponse({
            'message': 'Student updated successfully'
        })

    return JsonResponse({
        'message': 'Invalid request'
    }, status=400)
    

# Get student by their id.
def get_student(request, id):

    student = Student.objects.get(id=id)

    return JsonResponse({
        'id': student.id,
        'name': student.name,
        'age': student.age,
        'email': student.email,
        'department': student.department
    })

        
            

        
