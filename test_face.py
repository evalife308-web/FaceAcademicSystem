import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from students.face_engine import get_face_embedding

embedding = get_face_embedding("test.jpg")

print(embedding)