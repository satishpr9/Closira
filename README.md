# Bloom Aesthetics Clinic - AI Support Assistant

An AI-powered customer support assistant CLI application for Bloom Aesthetics Clinic. The assistant answers customer inquiries strictly based on a Standard Operating Procedure (SOP) document, escalates out-of-scope queries or complaints to human agents, and qualifies leads at the end of the interaction.

## Project Structure

```
├── .env                          # Environment variables (API Keys)
├── app.py                        # Main CLI application entrypoint
├── prompt_design.md              # Documentation on prompt engineering design
├── requirements.txt              # Python package dependencies
├── sop.json                      # Standard Operating Procedure (SOP) data
└── test_transcripts/             # Reference conversational logs
    ├── faq_test.txt              # Standard FAQ query flow
    ├── out_of_scope_test.txt     # Out of scope queries triggering escalation
    ├── escalation_test.txt       # Direct keyword-triggered escalations
    ├── lead_qualification_test.txt # Lead qualification collection example
    └── summary_test.txt          # Ending summary example output
```

## Prerequisites

- Python 3.8 or higher
- A Groq API Key (Llama-3.3-70b-versatile is used by default)

## Setup Instructions

1. **Clone or Navigate to the Directory**:
   Ensure you are in the project root directory:
   ```bash
   cd e:\Closira
   ```

2. **Configure Environment Variables**:
   Create a `.env` file in the root directory (or use the existing one) and populate it with your Groq API Key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

3. **Set Up a Virtual Environment** (Optional but recommended):
   Create and activate a virtual environment:
   ```bash
   # Create a virtual environment
   python -m venv .venv

   # Activate on Windows (PowerShell)
   .venv\Scripts\Activate.ps1

   # Activate on macOS/Linux
   source .venv/bin/activate
   ```

4. **Install Dependencies**:
   Install the required libraries listed in `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Start the CLI assistant by executing the main script:

```bash
python app.py
```

### Conversational commands:
* Type your query and press **Enter** to chat with the assistant.
* Type `exit` and press **Enter** to end the chat and proceed to the **Lead Qualification** flow.
