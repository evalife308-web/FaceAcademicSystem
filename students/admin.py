from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'matric_number', 'department', 'level', 'status')
    list_filter = ('status', 'department', 'level')
    search_fields = ('full_name', 'matric_number')

    actions = ['approve_students', 'reject_students']

    def approve_students(self, request, queryset):
        queryset.update(status='approved')

    def reject_students(self, request, queryset):
        queryset.update(status='rejected')

    approve_students.short_description = "Approve selected students"
    reject_students.short_description = "Reject selected students"