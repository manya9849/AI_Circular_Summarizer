# AI Academic Circular Summarizer & Action Extractor

## Overview
The AI Academic Circular Summarizer & Action Extractor is a Generative AI application that analyzes academic circulars and extracts the most important information automatically.

Colleges and universities often release long notices that contain important details such as exam schedules, deadlines, workshops, or placement announcements. This application uses the Gemini API to process circular text and generate a structured summary.

The system generates:
- A short summary of the circular
- Important deadlines mentioned
- Required actions for students or staff

---

## Features
- Automatic circular summarization
- Extraction of important deadlines
- Identification of required actions
- Structured and easy-to-read output
- Simple command-line interface

---

## Technologies Used
- Python
- Gemini API
- google-genai SDK
- Google Colab
- GitHub

---

## Project Structure

AI_Circular_Summarizer
│
├── app.py
├── requirements.txt
├── README.md
└── sample_circular
    
app.py – Main Python application  
requirements.txt – Python dependencies  
sample_inputs – Example circular files for testing

---

## Installation

Clone the repository:

git clone https://github.com/your-username/AI_Circular_Summarizer.git

cd AI_Circular_Summarizer


Install required dependencies:

pip install -r requirements.txt

---

## Running the Application

Run the program using:

pip install -r requirements.txt

python -m streamlit run app.py

The program will ask for:
- Gemini API key
- Circular text
- Target audience

After processing the input, the AI model will generate a structured summary.

---

## Example Output

SUMMARY
• Internal exams will begin on April 2  
• Assignment submission required before exams  

IMPORTANT DEADLINES
• March 28 – Assignment submission  
• April 2 – Internal exams  

STUDENT ACTIONS
• Submit assignments before the deadline  
• Bring ID card during the examination  

---

## Future Improvements
Possible enhancements include:
- Multi-language circular summaries
- Web interface using Streamlit
- WhatsApp message generator for announcements

---

## Author
Developed as part of a Generative AI Skill Development Lab project.