# Patient Record Updater Demo

A full-stack demo application that uses AI to update patient records based on doctor notes.

## Tech Stack
- Backend: Python with Flask
- Database: Firebase Firestore
- Frontend: Simple HTML + JavaScript
- AI: Google Gemini 1.5 Flash

## Setup

1. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

2. **Set up Firebase:**
   - Create a Firebase project
   - Enable Firestore
   - Create a service account and download the key JSON file
   - Set environment variable: `FIREBASE_SERVICE_ACCOUNT_KEY_PATH` to the path of the JSON file

3. **Set up Gemini API:**
   - Get a Gemini API key from Google AI Studio
   - Set environment variable: `GEMINI_API_KEY` to your API key

4. **Run the application:**
   ```
   python app.py
   ```

5. **Open your browser:**
   - Go to `http://localhost:5000`

## Usage

- Enter a patient ID
- Paste the existing patient profile as JSON (you can start with an empty object `{}`)
- Enter new doctor notes
- Click "Update Patient"
- The updated profile will be displayed and stored in Firestore

## Sample Existing Profile

```json
{
  "name": "John Doe",
  "age": 45,
  "conditions": ["Hypertension"],
  "medications": ["Lisinopril 10mg daily"],
  "allergies": ["Penicillin"]
}
```

## Sample Doctor Notes

"Patient reports improved blood pressure control. Added Metformin 500mg twice daily for newly diagnosed diabetes. No new allergies noted."