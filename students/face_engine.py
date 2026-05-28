import cv2
import numpy as np
from insightface.app import FaceAnalysis

# initialize model once
app = FaceAnalysis(name='buffalo_l')
app.prepare(ctx_id=0, det_size=(640, 640))


def get_face_embedding(image_path):
    """
    Convert image to face embedding vector
    """
    img = cv2.imread(image_path)

    faces = app.get(img)

    if len(faces) == 0:
        return None

    # take first face
    embedding = faces[0].embedding
    return embedding


def compare_faces(embedding1, embedding2, threshold=0.5):
    """
    Compare two face embeddings
    """
    if embedding1 is None or embedding2 is None:
        return False

    emb1 = np.array(embedding1, dtype=np.float32)
    emb2 = np.array(embedding2, dtype=np.float32)

    distance = np.linalg.norm(emb1 - emb2)

    return distance < threshold

import json
import numpy as np
import cv2

def verify_face(image_path, students):
    """
    Compare input face with stored embeddings
    students = queryset of approved students
    """

    img = cv2.imread(image_path)

    if img is None:
        return None

    faces = app.get(img)

    if len(faces) == 0:
        return None

    input_embedding = faces[0].embedding

    best_match = None
    best_score = 0.0

    for student in students:
        if not student.face_embedding:
            continue

        stored_embedding = np.array(json.loads(student.face_embedding))

        # cosine similarity
        score = np.dot(input_embedding, stored_embedding) / (
            np.linalg.norm(input_embedding) * np.linalg.norm(stored_embedding)
        )

        if score > best_score:
            best_score = score
            best_match = student

    # threshold (tune later)
    if best_score > 0.5:
        return best_match

    return None