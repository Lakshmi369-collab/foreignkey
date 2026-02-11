from django.shortcuts import render, redirect ,get_object_or_404
from .models import Course, Student 

# Home page
def home(request):
    return render(request, 'home.html')

# Add course page
def add_course(request):
    return render(request, 'add_course.html')

# Save course to DB
def add_coursedb(request):
    if request.method == "POST":
        course_name = request.POST.get('course')
        course_fee = request.POST.get('fee')

        course = Course(course_name=course_name, fee=course_fee)
        course.save()

        return redirect('add_course')

# Add student page
def add_student(request):
    courses = Course.objects.all()
    return render(request, 'add_student.html', {'course': courses})

# Save student to DB
def add_studentdb(request):
    if request.method == 'POST':
        student_name = request.POST['name']
        student_address = request.POST['address']
        age = request.POST['age']
        jdate = request.POST['jdate']
        sel = request.POST['sel']

        course1 = Course.objects.get(id=sel)

        student = Student(
            student_name=student_name,
            student_address=student_address,
            student_age=age,
            joining_date=jdate,
            course=course1
        )
        student.save()

        return redirect('add_student')

def show_details(request):
    student=Student.objects.all()
    return render(request,'show_details.html',{'students':student})

def edit(request,pk):
    student=Student.objects.get(id=pk)

    course=Course.objects.all()
    return render(request,'edit.html',{'stud':student,'course':course})

def editdb(request, pk):
    if request.method == "POST":
        student = Student.objects.get(id=pk)

        student.student_name = request.POST['name']
        student.student_address = request.POST['address']
        student.student_age = request.POST['age']

        student.joining_date = request.POST['jdate']
        sel = request.POST['sel']
        course1 = Course.objects.get(id=sel)
        student.course = course1

        student.save()
        return redirect('show_details')

def delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('show_details')



