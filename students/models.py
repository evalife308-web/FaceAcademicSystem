from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    matric_number = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=100)
    level = models.CharField(max_length=20)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    passport = models.ImageField(upload_to='students/')

# NEW FIELDS (face system)
    face_image = models.ImageField(upload_to='faces/', null=True, blank=True)
    face_embedding = models.TextField(null=True, blank=True)

    # NEW FIELD (approval system)
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
        ],
        default='pending'
    )

    def __str__(self):
        return self.full_name