# Data Directory

This directory is for storing sample PDF documents for testing the application.

## Usage

1. Place your PDF files in this directory
2. The application will process them when uploaded through the UI
3. You can also use the command line to ingest documents:

```bash
python backend/ingest.py data/your_document.pdf
```

## Sample Documents

You can add sample documents here for testing different personas:

- **Legal documents** for Contract Lawyer persona
- **Medical reports** for Medical Doctor persona  
- **Business plans** for Product Manager persona
- **Financial statements** for Financial Advisor persona
- **Educational materials** for Educator persona

## File Types

Currently supports:
- PDF files (.pdf)

Future support planned for:
- Word documents (.docx)
- Text files (.txt)
- Markdown files (.md) 