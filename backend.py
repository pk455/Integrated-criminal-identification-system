import cv2
import face_recognition
import numpy as np
import sqlite3
from datetime import datetime

# Initialize SQLite Database
try:
    conn = sqlite3.connect('face_database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS faces (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            face_encoding BLOB NOT NULL,
            date_added TEXT NOT NULL
        )
    ''')
    conn.commit()
    print("✅ Database initialized.")
except Exception as e:
    print(f"❌ Database error: {e}")
    exit()

# Load known faces from DB
def load_known_faces():
    try:
        cursor.execute("SELECT name, face_encoding FROM faces")
        known_faces = []
        known_names = []
        for row in cursor.fetchall():
            name, encoding = row
            known_names.append(name)
            known_faces.append(np.frombuffer(encoding, dtype=np.float64))
        print(f"✅ Loaded {len(known_faces)} faces from the database.")
        return known_faces, known_names
    except Exception as e:
        print(f"❌ Failed to load faces: {e}")
        return [], []

# Initialize with empty lists if the database is empty
known_faces, known_names = load_known_faces() or ([], [])

# Initialize Webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect faces
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
        matches = face_recognition.compare_faces(known_faces, face_encoding, tolerance=0.5)
        name = "Unknown"
        color = (0, 0, 255)  # Red for unknown

        if True in matches:
            first_match_index = matches.index(True)
            name = known_names[first_match_index]
            color = (0, 255, 0)  # Green for recognized
        else:
            # Add new face to DB
            name = f"Person_{len(known_names) + 1}"
            try:
                cursor.execute()
                "INSERT INTO faces (name, face_encoding, date_added) VALUES (?, ?, ?)",
                (name, face_encoding.tobytes(), datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
                conn.commit()
                known_faces.append(face_encoding)
                known_names.append(name)
            except Exception as e:
                print(f"❌ Failed to save face: {e}")

        # Draw rectangle and label
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
        cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.75, color, 2)

    # Display the result
    cv2.imshow('Face Recognition', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
conn.close()