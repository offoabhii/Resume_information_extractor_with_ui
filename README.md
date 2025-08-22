# Resume Information Extractor

A simple web-based application that allows users to upload a resume in PDF format and automatically extracts key details (Name, Contact, Experience, Education) using Google's Gemini AI API.

## Features
- Upload a PDF resume and extract text
- Automatically fetch and parse details via Gemini AI
- Display structured resume information in a clean UI

## Requirements
- Python 3.8+
- GEMINI_API_KEY (Google Generative AI API key)

## Installation
```bash
git clone <your-repo-url>
cd <your-project-folder>
pip install -r requirements.txt
```

## Environment Setup
Create a `.env` file and add:
```
GEMINI_API_KEY=your_api_key_here
```

## Run the App
```bash
python app.py
```
The app will launch with a Gradio interface and can be accessed in the browser.

## File Structure
- `app.py` - Main application using Gradio for UI
- `backend.py` - Handles PDF parsing and Gemini API calls

## License
This project is licensed under the MIT License.