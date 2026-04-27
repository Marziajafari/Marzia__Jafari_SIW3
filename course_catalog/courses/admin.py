from django.contrib import admin   
from .models import Category, Instructor, Course


class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'instructor', 'approved', 'created_at')
    list_filter = ('approved', 'category', 'instructor')
    search_fields = ('title', 'description')
    actions = ['approve_courses']

    def approve_courses(self, request, queryset):
        updated = queryset.update(approved=True)
        self.message_user(request, f'{updated} course(s) approved successfully.')

    approve_courses.short_description = 'Approve selected courses'


admin.site.register(Category)
admin.site.register(Instructor)
admin.site.register(Course, CourseAdmin)
