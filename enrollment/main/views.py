from django.shortcuts import render
from django.db import models
from django.contrib import messages

def login(request):
    if request.method == 'POST':
        stud_id = request.POST.get('stud_id')
        dob = request.POST.get('dob')
        try:
            student = Student.objects.get(stud_id=stud_id, dob=dob)
            return render(request, 'main/dashboard.html', {'student': student})
        except Student.DoesNotExist:
            messages.error(request, 'Invalid Student ID or Date of Birth')

    return render(request, 'main/login.html')

def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('fname', '').lower()
        last_name = request.POST.get('lname', '').lower()
        middle_name = request.POST.get('mname', '').lower()
        dob = request.POST.get('dob')
        contact = request.POST.get('contact')
        address = request.POST.get('address')
        email = request.POST.get('email')
        gender = request.POST.get('gender', '').lower()

        student = Student.objects.create( 
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            dob=dob,
            contact=contact,
            address=address,
            email=email,
            gender=gender
        )

        return render(request, 'main/register_success.html', {
            'student': student,
            'student_id': student.stud_id
        })
    

    return render(request, 'main/register.html', )

class Student(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]

    stud_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50, db_column='stud_fname')
    last_name = models.CharField(max_length=50, db_column='stud_lname')
    middle_name = models.CharField(max_length=50, blank=True, null=True, db_column='stud_mname')
    dob = models.DateField(db_column='stud_dob')
    contact = models.CharField(max_length=15, db_column='stud_contact')
    address = models.TextField(db_column='stud_address')
    email = models.EmailField(blank=True, null=True, db_column='stud_email')
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES, db_column='stud_gender')

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'student'