from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from django.middleware.csrf import get_token
from django.views.decorators.csrf import csrf_protect

# Create your views here.
@csrf_protect
def add_student(request):
    if request.method == 'POST':
        # student data on form
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        student_id = request.POST.get('student_id')
        gender = request.POST.get('gender')
        # date_of_birth = request.POST.get('date_of_birth')
        student_class = request.POST.get('student_class')
        religion = request.POST.get('religion')
        joining_date = request.POST.get('joining_date')
        mobile_number = request.POST.get('mobile_number')
        # section = request.POST.get('section')
        student_image = request.FILES.get('student_image')
        #parent data on form
        father_name = request.POST.get('father_name')
        father_occupation = request.POST.get('father_occupation')
        father_mobile = request.POST.get('father_mobile')
        # father_email = request.POST.get('father_email')
        mother_name = request.POST.get('mother_name')
        mother_occupation = request.POST.get('mother_occupation')
        mother_mobile = request.POST.get('mother_mobile')
        # mother_email = request.POST.get('mother_email')
        # present_address = request.POST.get('present_address')
        # permanent_address = request.POST.get('permanent_address')
        guardian_name = request.POST.get('guardian_name')
        guardian_occupation = request.POST.get('guardian_occupation')
        guardian_mobile = request.POST.get('guardian_mobile')
        current_address = request.POST.get('current_address')
        admission_number = request.POST.get('admission_number')
        
        # save parent information FIRST
        parent = Parent.objects.create(
            father_name = father_name,
            father_occupation = father_occupation,
            father_mobile = father_mobile,
            # father_email = father_email,
            mother_name = mother_name,
            mother_occupation = mother_occupation,
            mother_mobile = mother_mobile,
            guardian_name = guardian_name,
            guardian_occupation = guardian_occupation,
            guardian_mobile = guardian_mobile,
            # mother_email = mother_email,
            # present_address = present_address,
            # permanent_address = permanent_address
            current_address = current_address
        )
        
        # save student information AFTER parent is created
        student = Student.objects.create(
            first_name = first_name,
            last_name = last_name,
            student_id = student_id,
            gender = gender,
            # date_of_birth = date_of_birth,
            student_class = student_class,
            religion = religion,
            joining_date = joining_date,
            mobile_number = mobile_number,
            admission_number = admission_number,
            # section = section,
            student_image = student_image,
            parents = parent  # Link to the parent just created
        )
        
        messages.success(request, 'Student added successfully')
        return redirect('student_list')
    
    # Ensure CSRF token is generated for GET requests
    context = {'csrf_token': get_token(request)}
    return render(request, 'students/add-student.html', context)

def student_list(request):
    return render (request, 'students/students.html')

def edit_student(request):
    return render (request, 'students/edit-student.html')

def view_student(request):
    return render (request, 'students/student-details.html')

