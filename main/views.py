from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student, College, Course, Category, StudentCourse, Freshman
from django.http import JsonResponse

def login(request):
    if request.method == 'POST':
        print("STEP 2 POST triggered")
        stud_id = request.POST.get('stud_id')
        dob = request.POST.get('dob')
        

        try:
            student = Student.objects.get(stud_id=stud_id, dob=dob)
            student_course = StudentCourse.objects.get(student=student)
            college = student_course.college
            course = college.course
            return render(request, 'main/dashboard.html', {
                'student': student,
                'college': college,
                'course': course,
            })
        except Student.DoesNotExist:
            messages.error(request, 'Invalid Student ID or Date of Birth')

    return render(request, 'main/login.html')

def register(request):
    if request.method == 'POST':
        request.session.clear()
        first_name = request.POST.get('fname', '').lower()
        last_name = request.POST.get('lname', '').lower()
        middle_name = request.POST.get('mname', '').lower()
        dob = request.POST.get('dob')
        contact = request.POST.get('contact')
        address = request.POST.get('address')
        email = request.POST.get('email')
        gender = request.POST.get('gender', '').lower()

        print("STEP 1 POST triggered")
        request.session['student_details'] = {
            'first_name': first_name,
            'last_name': last_name,
            'middle_name': middle_name,
            'dob': dob,
            'contact': contact,
            'address': address,
            'email': email,
            'gender': gender,
        }
        return render(request, 'main/step2.html')
    
    return render(request, 'main/register.html', )

def step2(request):
    if request.method == 'POST':
        category_name = request.POST.get('student_type')
        college_name = request.POST.get('college')
        course_id = request.POST.get('courses')
        print("STEP 2 POST triggered")
        try:
            category = Category.objects.get(category_name=category_name)
            course = Course.objects.get(course_id=course_id)
            college = College.objects.get(college_name=college_name, course=course)
        except Category.DoesNotExist:
            return render(request, 'main/step2.html', {'error': 'Invalid category selected.'})
        

        request.session['student_details'].update({
            'category_id': category.category_id,
            'college_id': college.college_id,
            'course_id': course.course_id
        })

        request.session.modified = True
        print(request.session.get('student_details', {}))
        
        if category_name.lower() == 'freshman':
            return render(request, 'main/freshman.html')

    return render(request, 'main/step2.html')

def freshman_academic_history(request):
    if request.method == 'POST':
        # Fetch student details from the session
        student_details = request.session.get('student_details', {})
        category_id = student_details.get('category_id')
        college_id = student_details.get('college_id')

        college = College.objects.get(pk=college_id)
        category = Category.objects.get(pk=category_id)
        course = college.course
        print("DEBUG SHIT")
        print(college, category)

        # Get form values
        shs_name = request.POST.get('senior_high_school')
        shs_track = request.POST.get('strand')
        year_graduated = request.POST.get('year_graduated')
        gwa = request.POST.get('gwa')

        # Handle file uploads
        report_card = None
        good_moral_cert = None
        
        Freshman.objects.create(
            senior_high_school=shs_name,
            strand=shs_track,
            year_graduated=year_graduated,
            gwa=gwa,
            report_card=report_card,
            good_moral_certificate= good_moral_cert
        )

        
        student = Student.objects.create(
            first_name=student_details.get('first_name'),
            last_name=student_details.get('last_name'),
            middle_name=student_details.get('middle_name'),
            dob=student_details.get('dob'),
            contact=student_details.get('contact'),
            address=student_details.get('address'),
            email=student_details.get('email'),
            gender=student_details.get('gender'),
        )

        StudentCourse.objects.create(
            student=student,
            college=college,
            category=category,
        )

        
        return render(request, 'main/register_success.html', {
            'student_id': student.stud_id,
            'student': student,
            'college': college,
            'course': course,
        })

    return render(request, 'main/freshman_academic_history.html')

def get_courses(request):
    college_name = request.GET.get('college')

    if not college_name:
        return JsonResponse({'error': 'Missing college parameter'}, status=400)

    colleges = College.objects.filter(college_name=college_name)

    course_list = [
        {
            'course_id': college.course.course_id,
            'course_name': college.course.course_name
        }
        for college in colleges
    ]

    return JsonResponse({'courses': course_list})