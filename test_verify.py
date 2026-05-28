import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from students.face_engine import verify_face
from students.models import Student

result = verify_face("test.jpg", Student.objects.filter(status="approved"))

if result:
    print("MATCH:", result.full_name)
else:
    print("NO MATCH")