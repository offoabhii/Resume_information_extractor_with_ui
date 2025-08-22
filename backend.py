# backend.py
import os
import PyPDF2
import requests
import json

def extract_resume_text(pdf_path):
    # ... (your existing function, no changes)
    if not os.path.exists(pdf_path):
        print(f"Error: The file '{pdf_path}' was not found.")
        return None
    resume_text = ""
    try:
        with open(pdf_path, 'rb') as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            for page in pdf_reader.pages:
                resume_text += page.extract_text()
    except Exception as e:
        print(f"An error occurred while processing the PDF: {e}")
        return None
    return resume_text


def get_resume_details_from_gemini(resume_text, api_key):
    # ... (your existing function, no changes)
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable not set.")
        return None
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    prompt = f"""
    As an expert resume parser, analyze the following resume text and extract the following information. 
    Provide the output in a clean JSON format. The JSON object should have these exact keys: "name", "contact_details", "experience", "education".
    - For "contact_details", include phone number and email.
    - For "experience", list each job title, company, and the duration.
    - For "education", list the degree, university, and graduation year.
    - For "total_experience_years", calculate the sum of all work
    Resume Text:
    ---
    {resume_text}
    ---
    """
    headers = {
        'Content-Type': 'application/json',
        'x-goog-api-key': api_key
    }
    data = {"contents": [{"parts": [{"text": prompt}]}]}
    print("\n--- Sending request to Gemini API... ---")
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        api_response_text = response.json()['candidates'][0]['content']['parts'][0]['text']
        cleaned_json_text = api_response_text.strip().replace('```json', '').replace('```', '')
        print("--- Received response from Gemini API ---")
        return json.loads(cleaned_json_text)
    except requests.exceptions.RequestException as e:
        print(f"An error occurred making the API request: {e}")
        print(f"Response Body: {response.text if 'response' in locals() else 'No response'}")
        return None
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        print(f"Error parsing API response: {e}")
        return None
