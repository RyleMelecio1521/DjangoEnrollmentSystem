from django.db import models

# Create your models here.
class Student(models.Model):
    stud_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    dob = models.DateField()
    contact = models.CharField(max_length=20)
    address = models.TextField()
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=10)
    registration_timestamp = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.last_name}, {self.first_name}"

class College(models.Model):
    college_id = models.AutoField(primary_key=True)
    college_name = models.CharField(max_length=255)
    course = models.ForeignKey('Course', on_delete=models.CASCADE)

    class Meta:
        db_table = 'college'

    def __str__(self):
        return self.college_name

class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_name = models.CharField(max_length=255)

    class Meta:
        db_table = 'course'
    
    def __str__(self):
        return self.course_name

class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=255)

    class Meta:
        db_table = 'category'

class StudentCourse(models.Model):
    sc_id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    college = models.ForeignKey(College, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    class Meta:
        db_table = 'student_course'

class Freshman(models.Model):
    senior_high_school = models.CharField(max_length=255)
    strand = models.CharField(max_length=20, choices=[('STEM', 'STEM'), ('ABM', 'ABM'), ('GAS', 'GAS'), ('HUMSS', 'HUMSS'), ('TVL', 'TVL')])
    year_graduated = models.CharField(max_length=4)
    gwa = models.DecimalField(max_digits=4, decimal_places=2)
    report_card = models.FileField(upload_to='freshman_report_cards/')
    good_moral_certificate = models.FileField(upload_to='freshman_good_moral_certificates/')
    
    class Meta:
        db_table = 'freshman_academic_history'