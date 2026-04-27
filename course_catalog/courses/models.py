from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):     
        return self.name


class Instructor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):            #to show name instead of object in admin panel
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE)

    approved = models.BooleanField(default=False)  #

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title