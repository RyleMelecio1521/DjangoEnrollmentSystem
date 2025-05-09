from django.contrib import admin
from .models import Course, College, Category
# Register your models here.

class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_id', 'course_name')

class CollegeAdmin(admin.ModelAdmin):
    list_display = ('college_id', 'college_name', 'course')

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_id', 'category_name')

admin.site.register(Course, CourseAdmin)
admin.site.register(College, CollegeAdmin)
admin.site.register(Category, CategoryAdmin)