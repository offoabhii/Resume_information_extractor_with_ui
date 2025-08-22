# app.py
import gradio as gr
import os
from backend import extract_resume_text, get_resume_details_from_gemini

def process_resume_and_get_details(pdf_file):
    """
    This is the core function that Gradio will call.
    It takes a file input and returns a string for the output text box.
    """
    if pdf_file is None:
        return "Please upload a PDF file first."

    # Gradio provides a temporary file object, we need its path
    pdf_path = pdf_file.name

    # --- Step 1: Extract text from the PDF ---
    resume_text = extract_resume_text(pdf_path)
    if not resume_text:
        return "Error: Failed to extract text from the PDF. The PDF might be image-based or corrupted."

    # --- Step 2: Get API Key and call Gemini ---
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Error: GEMINI_API_KEY environment variable is not set on the server."
        
    parsed_details = get_resume_details_from_gemini(resume_text, api_key)

    # --- Step 3: Format and return the results ---
    if parsed_details:
        return format_details_for_display(parsed_details)
    else:
        return "Error: Could not retrieve or parse details from the Gemini API. Check the console for more details."

def format_details_for_display(details):
    """Formats the parsed dictionary into a clean string for the UI."""
    lines = ["========== RESUME DETAILS ==========\n"]
    lines.append(f"👤 Name: {details.get('name', 'Not found')}\n")
    
    contact = details.get('contact_details', {})
    if isinstance(contact, dict):
        lines.append(f"📞 Contact: {contact.get('phone', 'Not found')} | 📧 Email: {contact.get('email', 'Not found')}\n")
    else:
        lines.append(f"📞📧 Contact: {contact}\n")

    # --- UPDATED EXPERIENCE SECTION ---
    # Get the total experience, defaulting to 'N/A' if not found
    total_exp = details.get('total_experience_years', 'N/A')
    lines.append(f"--- Experience (Total: {total_exp} years) ---")
    
    experience = details.get('experience', [])
    if experience:
        for job in experience:
            # Removed the incorrect "Combined_Experience" line from the loop
            lines.append(f"  • Role: {job.get('job_title', 'N/A')}\n    Company: {job.get('company', 'N/A')}\n    Duration: {job.get('duration', 'N/A')}\n")
    else:
        lines.append("  No experience details found.\n")

    lines.append("--- Education ---")
    education = details.get('education', [])
    if education:
        for edu in education:
            lines.append(f"  • Degree: {edu.get('degree', 'N/A')}\n    University: {edu.get('university', 'N/A')}\n    Year: {edu.get('graduation_year', 'N/A')}\n")
    else:
        lines.append("  No education details found.\n")
        
    lines.append("==========================================")
    return "\n".join(lines)

# --- Check for API Key on startup ---
if not os.getenv("GEMINI_API_KEY"):
    print("FATAL ERROR: The GEMINI_API_KEY environment variable is not set.")
    print("Please set the variable before running the application.")
    exit()

# --- Create and launch the Gradio Interface ---
iface = gr.Interface(
    fn=process_resume_and_get_details,
    inputs=gr.File(label="Upload Resume PDF", file_types=[".pdf"]),
    outputs=gr.Textbox(label="Resume Details", lines=20, interactive=False),
    title="📄 Resume Information Extractor",
    description="Upload a resume in PDF format to automatically extract key information using Google's Gemini AI. The process may take a few seconds.",
    theme="soft"
)

if __name__ == "__main__":
    iface.launch(share=True)
