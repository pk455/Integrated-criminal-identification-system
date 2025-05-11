# Integrated-criminal-identification-system
To develop a facial recognition-based system for the Police that identifies criminals in real-time using webcam input by matching detected faces with a stored criminal database.

This is a mobile and backend-based system that helps the Police identify criminals using facial recognition. The system scans or captures a photo of a person and matches it against a criminal database to retrieve their details.

## Features

- 📸 Camera integration to capture suspect's photo
- 🧠 Face recognition using MTCNN and `face_recognition` library
- 🗄️ Criminal data stored in a MySQL database
- 📲 Flutter frontend with splash screen, login, home, and result pages
- 🔄 Seamless communication between Flutter frontend and Python backend
- 🧾 Criminal details such as name, age, origin, crime, sentence, etc. are displayed after recognition

## Tech Stack

- **Frontend**: Flutter
- **Backend**: Python (Flask), OpenCV, face_recognition, MTCNN
- **Database**: MySQL
- **Hosting**: Backend hosted locally or on another machine in the network

## How It Works

1. The app starts with a splash screen and then moves to a login screen.
2. After login, users are taken to the homepage where they can click or scan a photo.
3. The photo is sent to the Python backend via an API endpoint (`/api/v1/faceR`).
4. The backend detects and encodes the face, then matches it with existing encodings in the MySQL database.
5. If a match is found, the backend returns the criminal's details to the app.
6. The app displays the result in a well-designed UI.

## Database Schema

| Field         | Type         | Description                     |
|---------------|--------------|---------------------------------|
| FACEID        | INT          | Unique face ID                  |
| FIRSTNAME     | VARCHAR      | First name of criminal          |
| LASTNAME      | VARCHAR      | Last name of criminal           |
| ORIGIN        | VARCHAR      | Place of origin                 |
| AGE           | INT          | Age of criminal                 |
| BLOODGROUP    | VARCHAR      | Blood group                     |
| CRIMECOMMITTED| TEXT         | Crime committed                 |
| SENTENCE      | TEXT         | Sentence given                  |
| FATHERSNAME   | VARCHAR      | Father’s name                   |
| PHOTO         | VARCHAR      | Path to criminal's image file   |

## Setup Instructions

### Backend (Python)

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install flask opencv-python face_recognition mtcnn mysql-connector-python

