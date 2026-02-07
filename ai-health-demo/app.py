from flask import Flask, request, jsonify, send_from_directory
import firebase_admin
from firebase_admin import credentials, firestore
import google.generativeai as genai
import os
import json

GEMINI_API_KEY = "AIzaSyCQYYkOLy9GbHXvIedJEcVxt7QXVf8-qmQ"


# Initialize Firebase
# Note: Set FIREBASE_SERVICE_ACCOUNT_KEY_PATH environment variable to the path of your service account key JSON file
cred = credentials.Certificate(os.getenv('FIREBASE_SERVICE_ACCOUNT_KEY_PATH'))
firebase_admin.initialize_app(cred)
db = firestore.client()

# Initialize Gemini
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/update_patient', methods=['POST'])
def update_patient():
    try:
        data = request.get_json()
        patient_id = data['patient_id']
        existing_profile = data['existing_profile']
        new_doctor_notes = data['new_doctor_notes']

        prompt = f"""
You are a medical record assistant. Your task is to update a patient's longitudinal record.

Current patient profile (JSON):

{json.dumps(existing_profile, indent=2)}

New doctor notes:

{new_doctor_notes}

Instructions:
- Update the patient record by incorporating any new information from the notes.
- Preserve all previous information unless it is clearly contradicted or updated by the new notes.
- Do not hallucinate or add new conditions, medications, or information not present in the notes or existing profile.
- Maintain continuity over time.
- Return ONLY valid JSON representing the updated patient profile. No additional text or explanations.

Updated profile:
"""

        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        updated_profile_str = response.text.strip()

        # Remove any potential markdown code blocks
        if updated_profile_str.startswith('```json'):
            updated_profile_str = updated_profile_str[7:]
        if updated_profile_str.endswith('```'):
            updated_profile_str = updated_profile_str[:-3]
        updated_profile_str = updated_profile_str.strip()

        updated_profile = json.loads(updated_profile_str)

        # Store in Firestore
        db.collection('patients').document(patient_id).set(updated_profile)

        return jsonify(updated_profile)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)