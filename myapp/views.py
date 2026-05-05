from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Read (List all students) 
def student_list(request):

    students = Student.objects.all()

    return render(request, 'student_list.html',{
        'students': students
    })

# Create new student
def student_add(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        city = request.POST.get('city')
        Student.objects.create(name=name, age=age, city=city)
        return redirect('student_list')
    return render(request, 'student_add.html')

# update student
def student_edit(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.city = request.POST.get('city')
        student.save()
        return redirect('student_list')
    return render(request, 'student_edit.html', {'student': student})

# delete student
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

