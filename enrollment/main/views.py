from django.shortcuts import render
from django.db import models
from django.contrib import messages
from supabase import create_client, Client
from django.http import JsonResponse

url = "https://sutmhhvjnbshaabbqswa.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InN1dG1oaHZqbmJzaGFhYmJxc3dhIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc0NjM2OTE1NiwiZXhwIjoyMDYxOTQ1MTU2fQ.CbgpHAJnDMIWicrA8axX6g9eEw-P591BP3bsiEBl_VQ"  # Replace with your Supabase Service Role API key
supabase = create_client(url, key)

def upload_to_supabase(file, filename):
    try:
        print("Starting upload...")
        file_data = file.read()

        bucket_name = "student-photos"
        file_path = f"students/{filename}"

        response = supabase.storage.from_(bucket_name).upload(file_path, file_data, {"content-type": file.content_type})

        if isinstance(response, dict) and response.get("error"):
            print("Upload error:", response["error"])
            return None

        file_url = f"https://sutmhhvjnbshaabbqswa.supabase.co/storage/v1/object/public/{bucket_name}/{file_path}"
        return file_url

    except Exception as e:
        print(f"Upload failed: {e}")
        return None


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
        
        photo = request.FILES.get('photo')
        photo_url = None

        if not photo:
            messages.error(request, "No photo uploaded")
        else:
            photo_url = upload_to_supabase(photo, photo.name)
            if not photo_url:
                messages.error(request, "Photo upload failed")
            else:
                print(f"Photo uploaded successfully: {photo_url}")

        student = Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            dob=dob,
            contact=contact,
            address=address,
            email=email,
            gender=gender,
            photo=photo_url
        )

        return render(request, 'main/step2.html', {
            'student': student,
            'student_id': student.stud_id
        })

    return render(request, 'main/register.html')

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
    photo = models.TextField(blank=True, null=True, db_column='stud_photo')

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'student'

class College(models.Model):
    college_id = models.AutoField(primary_key=True)
    college_name = models.CharField(max_length=255)
    course = models.ForeignKey('Course', on_delete=models.CASCADE)

    class Meta:
        db_table = 'college'

class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_name = models.CharField(max_length=255)

    class Meta:
        db_table = 'course'
    

