{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "ff94d56c-4b66-4c58-a7ca-bac75b051804",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: google-generativeai in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (0.8.5)\n",
      "Requirement already satisfied: PyPDF2 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (3.0.1)\n",
      "Requirement already satisfied: google-ai-generativelanguage==0.6.15 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-generativeai) (0.6.15)\n",
      "Requirement already satisfied: google-api-core in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-generativeai) (2.25.1)\n",
      "Requirement already satisfied: google-api-python-client in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-generativeai) (2.179.0)\n",
      "Requirement already satisfied: google-auth>=2.15.0 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-generativeai) (2.40.3)\n",
      "Requirement already satisfied: protobuf in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-generativeai) (5.29.5)\n",
      "Requirement already satisfied: pydantic in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-generativeai) (2.11.7)\n",
      "Requirement already satisfied: tqdm in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-generativeai) (4.67.1)\n",
      "Requirement already satisfied: typing-extensions in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-generativeai) (4.14.1)\n",
      "Requirement already satisfied: proto-plus<2.0.0dev,>=1.22.3 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-ai-generativelanguage==0.6.15->google-generativeai) (1.26.1)\n",
      "Requirement already satisfied: googleapis-common-protos<2.0.0,>=1.56.2 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-api-core->google-generativeai) (1.70.0)\n",
      "Requirement already satisfied: requests<3.0.0,>=2.18.0 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-api-core->google-generativeai) (2.32.4)\n",
      "Requirement already satisfied: grpcio<2.0.0,>=1.33.2 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-api-core[grpc]!=2.0.*,!=2.1.*,!=2.10.*,!=2.2.*,!=2.3.*,!=2.4.*,!=2.5.*,!=2.6.*,!=2.7.*,!=2.8.*,!=2.9.*,<3.0.0dev,>=1.34.1->google-ai-generativelanguage==0.6.15->google-generativeai) (1.74.0)\n",
      "Requirement already satisfied: grpcio-status<2.0.0,>=1.33.2 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-api-core[grpc]!=2.0.*,!=2.1.*,!=2.10.*,!=2.2.*,!=2.3.*,!=2.4.*,!=2.5.*,!=2.6.*,!=2.7.*,!=2.8.*,!=2.9.*,<3.0.0dev,>=1.34.1->google-ai-generativelanguage==0.6.15->google-generativeai) (1.71.2)\n",
      "Requirement already satisfied: cachetools<6.0,>=2.0.0 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-auth>=2.15.0->google-generativeai) (5.5.2)\n",
      "Requirement already satisfied: pyasn1-modules>=0.2.1 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-auth>=2.15.0->google-generativeai) (0.4.2)\n",
      "Requirement already satisfied: rsa<5,>=3.1.4 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-auth>=2.15.0->google-generativeai) (4.9.1)\n",
      "Requirement already satisfied: charset_normalizer<4,>=2 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from requests<3.0.0,>=2.18.0->google-api-core->google-generativeai) (3.4.2)\n",
      "Requirement already satisfied: idna<4,>=2.5 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from requests<3.0.0,>=2.18.0->google-api-core->google-generativeai) (3.10)\n",
      "Requirement already satisfied: urllib3<3,>=1.21.1 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from requests<3.0.0,>=2.18.0->google-api-core->google-generativeai) (2.5.0)\n",
      "Requirement already satisfied: certifi>=2017.4.17 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from requests<3.0.0,>=2.18.0->google-api-core->google-generativeai) (2025.7.14)\n",
      "Requirement already satisfied: pyasn1>=0.1.3 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from rsa<5,>=3.1.4->google-auth>=2.15.0->google-generativeai) (0.6.1)\n",
      "Requirement already satisfied: httplib2<1.0.0,>=0.19.0 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-api-python-client->google-generativeai) (0.22.0)\n",
      "Requirement already satisfied: google-auth-httplib2<1.0.0,>=0.2.0 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-api-python-client->google-generativeai) (0.2.0)\n",
      "Requirement already satisfied: uritemplate<5,>=3.0.1 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from google-api-python-client->google-generativeai) (4.2.0)\n",
      "Requirement already satisfied: pyparsing!=3.0.0,!=3.0.1,!=3.0.2,!=3.0.3,<4,>=2.4.2 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from httplib2<1.0.0,>=0.19.0->google-api-python-client->google-generativeai) (3.2.3)\n",
      "Requirement already satisfied: annotated-types>=0.6.0 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from pydantic->google-generativeai) (0.7.0)\n",
      "Requirement already satisfied: pydantic-core==2.33.2 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from pydantic->google-generativeai) (2.33.2)\n",
      "Requirement already satisfied: typing-inspection>=0.4.0 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from pydantic->google-generativeai) (0.4.1)\n",
      "Requirement already satisfied: colorama in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from tqdm->google-generativeai) (0.4.6)\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    }
   ],
   "source": [
    "pip install google-generativeai PyPDF2"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "06eb17cd-e97d-4da2-a6ef-f5d17356e00f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "API Key has been set: True\n"
     ]
    }
   ],
   "source": [
    "import os\n",
    "\n",
    "os.environ['GOOGLE_API_KEY'] = \"AIzaSyAlFxwv5BU0w0bDZhRTrewyIubVDuSTfIM\"\n",
    "\n",
    "# Now, you can retrieve it in your code just like the original script does\n",
    "API_KEY = os.environ.get(\"GOOGLE_API_KEY\")\n",
    "\n",
    "# You can add a print statement to confirm it's set\n",
    "print(f\"API Key has been set: {API_KEY is not None}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "8a57a99c-74d0-46f4-94cd-f1e18d3fc2e0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "env: GOOGLE_API_KEY=\"AIzaSyAlFxwv5BU0w0bDZhRTrewyIubVDuSTfIM\"\n"
     ]
    }
   ],
   "source": [
    "%env GOOGLE_API_KEY=\"AIzaSyAlFxwv5BU0w0bDZhRTrewyIubVDuSTfIM\""
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ed1acaf6-6775-49c7-8989-241eb6f05ae6",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "8ac88933-7d47-450d-b481-7a770b3ba798",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: requests in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (2.32.4)\n",
      "Requirement already satisfied: charset_normalizer<4,>=2 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from requests) (3.4.2)\n",
      "Requirement already satisfied: idna<4,>=2.5 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from requests) (3.10)\n",
      "Requirement already satisfied: urllib3<3,>=1.21.1 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from requests) (2.5.0)\n",
      "Requirement already satisfied: certifi>=2017.4.17 in c:\\users\\abhishek.sharma\\appdata\\local\\programs\\python\\python313\\lib\\site-packages (from requests) (2025.7.14)\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    }
   ],
   "source": [
    "pip install requests"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "d19fc7b4-8170-4684-b460-9f6301f33f91",
   "metadata": {},
   "outputs": [],
   "source": [
    "!set GEMINI_API_KEY=\"AIzaSyAlFxwv5BU0w0bDZhRTrewyIubVDuSTfIM\""
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 10,
   "id": "1b1e5452-8624-4077-934a-af3c3b8a5745",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Error: GEMINI_API_KEY environment variable not set.\n"
     ]
    }
   ],
   "source": [
    "import os\n",
    "import PyPDF2\n",
    "import requests\n",
    "import json\n",
    "\n",
    "# --- Function from the previous step ---\n",
    "def extract_resume_text(pdf_path):\n",
    "    \"\"\"\n",
    "    Extracts text from a PDF file and returns it as a single string.\n",
    "    \"\"\"\n",
    "    if not os.path.exists(pdf_path):\n",
    "        print(f\"Error: The file '{pdf_path}' was not found.\")\n",
    "        return None\n",
    "\n",
    "    resume_text = \"\"\n",
    "    try:\n",
    "        with open(pdf_path, 'rb') as pdf_file:\n",
    "            pdf_reader = PyPDF2.PdfReader(pdf_file)\n",
    "            for page in pdf_reader.pages:\n",
    "                resume_text += page.extract_text()\n",
    "    except Exception as e:\n",
    "        print(f\"An error occurred while processing the PDF: {e}\")\n",
    "        return None\n",
    "    return resume_text\n",
    "\n",
    "# --- New function to interact with Gemini API ---\n",
    "def get_resume_details_from_gemini(resume_text, api_key):\n",
    "    \"\"\"\n",
    "    Sends resume text to the Gemini API and asks it to extract key details.\n",
    "    \"\"\"\n",
    "    if not api_key:\n",
    "        print(\"Error: GEMINI_API_KEY environment variable not set.\")\n",
    "        return None\n",
    "\n",
    "    url = \"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent\"\n",
    "    \n",
    "    # This is a carefully crafted prompt.\n",
    "    # We ask the model to act as an HR professional and return a JSON object.\n",
    "    # This structured approach is much more reliable than free-form questions.\n",
    "    prompt = f\"\"\"\n",
    "    As an expert resume parser, analyze the following resume text and extract the following information. \n",
    "    Provide the output in a clean JSON format. The JSON object should have these exact keys: \"name\", \"contact_details\", \"experience\", \"education\".\n",
    "    - For \"contact_details\", include phone number and email.\n",
    "    - For \"experience\", list each job title, company, and the duration.\n",
    "    - For \"education\", list the degree, university, and graduation year.\n",
    "\n",
    "    Resume Text:\n",
    "    ---\n",
    "    {resume_text}\n",
    "    ---\n",
    "    \"\"\"\n",
    "\n",
    "    headers = {\n",
    "        'Content-Type': 'application/json',\n",
    "        'x-goog-api-key': api_key\n",
    "    }\n",
    "\n",
    "    data = {\n",
    "        \"contents\": [\n",
    "            {\n",
    "                \"parts\": [\n",
    "                    {\n",
    "                        \"text\": prompt\n",
    "                    }\n",
    "                ]\n",
    "            }\n",
    "        ]\n",
    "    }\n",
    "\n",
    "    print(\"\\n--- Sending request to Gemini API... ---\")\n",
    "    try:\n",
    "        response = requests.post(url, headers=headers, json=data)\n",
    "        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)\n",
    "\n",
    "        # The actual content is nested in the response JSON\n",
    "        api_response_text = response.json()['candidates'][0]['content']['parts'][0]['text']\n",
    "        \n",
    "        # The model's output might include markdown backticks for the JSON block, so we clean them up.\n",
    "        cleaned_json_text = api_response_text.strip().replace('```json', '').replace('```', '')\n",
    "\n",
    "        print(\"--- Received response from Gemini API ---\")\n",
    "        return json.loads(cleaned_json_text)\n",
    "\n",
    "    except requests.exceptions.RequestException as e:\n",
    "        print(f\"An error occurred making the API request: {e}\")\n",
    "        print(f\"Response Body: {response.text if 'response' in locals() else 'No response'}\")\n",
    "        return None\n",
    "    except (KeyError, IndexError) as e:\n",
    "        print(f\"Error: Could not parse the API response structure. {e}\")\n",
    "        print(f\"API Raw Response: {response.json()}\")\n",
    "        return None\n",
    "    except json.JSONDecodeError as e:\n",
    "        print(f\"Error: Failed to decode JSON from the API response. {e}\")\n",
    "        print(f\"API Raw Text: {api_response_text}\")\n",
    "        return None\n",
    "\n",
    "\n",
    "def display_details(details):\n",
    "    \"\"\"\n",
    "    Prints the parsed resume details in a user-friendly format.\n",
    "    \"\"\"\n",
    "    if not details:\n",
    "        print(\"No details to display.\")\n",
    "        return\n",
    "\n",
    "    print(\"\\n\\n========== PARSED RESUME DETAILS ==========\")\n",
    "    print(f\"👤 Name: {details.get('name', 'Not found')}\")\n",
    "    \n",
    "    contact = details.get('contact_details', {})\n",
    "    if isinstance(contact, dict):\n",
    "        print(f\"📞 Contact: {contact.get('phone', 'Not found')} | 📧 Email: {contact.get('email', 'Not found')}\")\n",
    "    else:\n",
    "        print(f\"📞📧 Contact: {contact}\")\n",
    "\n",
    "    print(\"\\n--- Experience ---\")\n",
    "    experience = details.get('experience', [])\n",
    "    if experience:\n",
    "        for job in experience:\n",
    "            print(f\"  - Role: {job.get('job_title', 'N/A')}\")\n",
    "            print(f\"    Company: {job.get('company', 'N/A')}\")\n",
    "            print(f\"    Duration: {job.get('duration', 'N/A')}\\n\")\n",
    "    else:\n",
    "        print(\"  No experience details found.\")\n",
    "\n",
    "    print(\"--- Education ---\")\n",
    "    education = details.get('education', [])\n",
    "    if education:\n",
    "        for edu in education:\n",
    "            print(f\"  - Degree: {edu.get('degree', 'N/A')}\")\n",
    "            print(f\"    University: {edu.get('university', 'N/A')}\")\n",
    "            print(f\"    Year: {edu.get('graduation_year', 'N/A')}\\n\")\n",
    "    else:\n",
    "        print(\"  No education details found.\")\n",
    "    print(\"==========================================\")\n",
    "\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    # --- CONFIGURATION ---\n",
    "    resume_pdf_file = r\"C:\\Users\\Abhishek.Sharma\\Desktop\\Resume extraction\\resume.pdf\"  # <--- CHANGE THIS TO YOUR PDF FILE NAME\n",
    "    gemini_api_key = os.getenv(\"GEMINI_API_KEY\")\n",
    "\n",
    "    # --- EXECUTION ---\n",
    "    # 1. Extract text from the PDF\n",
    "    resume_text = extract_resume_text(resume_pdf_file)\n",
    "\n",
    "    if resume_text:\n",
    "        # 2. Send the text to Gemini for parsing\n",
    "        parsed_details = get_resume_details_from_gemini(resume_text, gemini_api_key)\n",
    "\n",
    "        # 3. Display the final, structured information\n",
    "        if parsed_details:\n",
    "            display_details(parsed_details)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "fbfc043f-fd36-4167-b1ce-f1311691b503",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "730efc6e-5fcd-43d1-8122-7e1549e6b1e5",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
