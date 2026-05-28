from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import StudentForm
from .face_engine import get_face_embedding, verify_face
from .models import Student
import json


def register_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            student = form.save(commit=False)

            # default approval status
            student.status = 'pending'

            # save first so image gets stored physically
            student.save()

            # now get saved image path
            image_path = student.passport.path

            # generate face embedding
            embedding = get_face_embedding(image_path)

            if embedding is not None:
                student.face_embedding = json.dumps(embedding.tolist())
                student.save()

            return redirect('register')

    else:
        form = StudentForm()

    return render(request, 'students/register.html', {'form': form})


import base64
import cv2
import numpy as np
from django.shortcuts import render
from django.http import HttpResponse
from .models import Student
from .face_engine import verify_face


def verify_student(request):
    result = None

    if request.method == "POST":
        image = request.FILES['image']

        temp_path = "temp.jpg"

        with open(temp_path, "wb+") as f:
            for chunk in image.chunks():
                f.write(chunk)

        approved_students = Student.objects.filter(status='approved')

        result = verify_face(temp_path, approved_students)

        if result is not None and result != "NO MATCH":
            return HttpResponse(f"""
                <h1>Login Successful</h1>
                <h2>Welcome {result.full_name}</h2>
                <p>Matric Number: {result.matric_number}</p>
                <p>Department: {result.department}</p>
                <p>Level: {result.level}</p>
                <p>Email: {result.email}</p>
                <p>Phone: {result.phone}</p>
            """)

        return HttpResponse("<h1>No Match Found</h1>")

    return render(request, "students/verify.html", {"result": result})

    return render(request, "students/verify.html", {"result": result})