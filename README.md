# Smart Resume Analyzer

A complete AI-powered Resume Analyzer web application built with Python Flask, HTML, CSS, and JavaScript. It converts the original terminal resume checker into a modern website with PDF upload, resume preview, ATS scoring, role-based skill matching, charts, suggestions, and downloadable reports.

## Features

- Responsive startup-style website with glassmorphism UI
- Home, upload, analysis dashboard, about, contact/footer sections
- Drag-and-drop PDF resume upload
- PDF text extraction using PyPDF2 with optional pdfplumber fallback
- Resume score out of 100
- ATS compatibility score
- Job role selection and skill match percentage
- Searchable role autocomplete with custom target role support
- Dynamic skill generation for roles such as AWS Cloud Engineer, DevOps Engineer, Prompt Engineer, Flutter Developer, Data Engineer, SAP Consultant, Ethical Hacker, and any custom role typed by the user
- Smart AI role detection with top 3 matching career roles
- Section-wise quality analysis for Skills, Projects, Experience, Education, and Certifications
- Learning roadmap generator and interview question generator
- Missing skills and recommended skills
- Education, skills, projects, experience, certifications, achievements detection
- Grammar and readability checks
- Repeated word detection
- Weak action word detection with stronger alternatives
- Resume length and formatting checks
- AI-style career suggestions, interview preparation, certifications, project ideas, headline, and summary generator
- Animated charts, progress bars, dark mode, upload loading state, voice guidance, and chatbot-style assistant
- Downloadable text analysis report, lightweight PDF report, skill roadmap, and interview question files

## Folder Structure

```text
Resume_analyzer/
  app.py
  main.py
  skills.py
  utils.py
  requirements.txt
  README.md
  data/
    sample_skills_dataset.json
    reports/
  static/
    script.js
    style.css
  templates/
    about.html
    base.html
    dashboard.html
    error.html
    index.html
    upload.html
  uploads/
```

## How to Run

1. Create and activate a virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Start the Flask website.

```bash
python app.py
```

4. Open the app in your browser.

```text
http://127.0.0.1:5000
```

You can also run:

```bash
python main.py
```

## Presentation Flow

1. Show the homepage and explain the professional UI.
2. Go to Upload Resume, select a job role, and upload a PDF.
3. Explain the dashboard scores: resume score, ATS score, skill match, and hiring chance.
4. Show the custom role intelligence panel and top 3 AI role suggestions.
5. Walk through detected skills, missing skills, section detection, grammar checks, weak action words, section quality, and formatting issues.
6. Show AI suggestions, interview tips, certifications, companies, project ideas, roadmap, headline, and summary.
7. Download the text report, PDF report, skill roadmap, or interview questions and mention that report files are stored in `data/reports`.

## Sample Screenshot Ideas

- Homepage hero with resume-themed animated card
- Drag-and-drop upload page with role selection
- Dashboard score cards and progress charts
- Custom role autocomplete input on the upload page
- Missing skills and section detection panels
- Role intelligence, roadmap, interview preparation, and smart suggestions panels
- Resume preview and downloadable report button

## Notes

This project uses heuristic AI-style analysis, which means it does not require paid API keys. You can improve it later by connecting an LLM API, adding login/signup with SQLite, storing full resume history per user, or generating PDF reports.
