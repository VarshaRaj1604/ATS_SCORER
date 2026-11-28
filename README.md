# ATS_SCORER

# ATS Resume Analyzer

An AI-powered resume analysis application that evaluates resumes against job descriptions, identifies skill gaps, and provides actionable recommendations to improve ATS compatibility.

## Overview

ATS Resume Analyzer helps job seekers understand how well their resumes match a particular job description.

The application uses Natural Language Processing (NLP), Machine Learning, and Large Language Models (LLMs) to analyze resume content, extract skills, compare job requirements, and generate personalized feedback.

## Key Features

- **ATS Score Analysis:** Evaluates resumes using multiple scoring components.
- **Resume Parsing:** Extracts relevant information, skills, and keywords from PDF and DOC/DOCX resumes.
- **Job Description Matching:** Compares resume content with job requirements.
- **Skill Validation:** Identifies skills supported by resume evidence.
- **Skill Gap Analysis:** Highlights missing skills relevant to the target role.
- **Semantic Similarity:** Uses a fine-tuned MPNet Sentence Transformer model for semantic matching.
- **AI-Powered Feedback:** Generates resume improvement suggestions.
- **Strengths & Critical Issues:** Identifies strong areas and sections that need improvement.
- **PDF Reports:** Generates downloadable analysis reports.
- **User Authentication:** Integrates Supabase authentication.
- **Analysis History:** Supports storing and retrieving previous analyses.

## Tech Stack

| Category                  | Technologies                        |
| ------------------------- | ----------------------------------- |
| Programming Language      | Python                              |
| Backend                   | FastAPI                             |
| Frontend                  | Streamlit                           |
| Machine Learning          | Scikit-learn, Sentence Transformers |
| NLP                       | spaCy                               |
| LLM Integration           | Groq API                            |
| Semantic Model            | Fine-tuned MPNet                    |
| Database & Authentication | Supabase                            |
| PDF Processing            | PyPDF2, pdfplumber                  |
| PDF Generation            | ReportLab                           |
| Similarity Matching       | Cosine Similarity, RapidFuzz        |

## Project Structure

```text
ATS_SCORER/
│
├── backend/
│   ├── api/
│   │   ├── auth.py
│   │   └── routes.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── database/
│   │   └── supabase_db.py
│   │
│   ├── models/
│   │   └── schemas.py
│   │
│   ├── services/
│   │   ├── ats_scorer.py
│   │   ├── feedback_engine.py
│   │   ├── groq_parser.py
│   │   ├── jd_matcher.py
│   │   ├── resume_analyzer.py
│   │   └── resume_parser.py
│   │
│   ├── templates/
│   └── utils/
│
├── frontend/
│   ├── assets/
│   ├── components/
│   ├── services/
│   │   └── streamlit_app.py
│   └── views/
│
├── mpnet_finetuned/
│   └── (Local model files - not included in GitHub)
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/VarshaRaj1604/ATS_SCORER.git
cd ATS_SCORER
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Add the following variables:

```env
GROQ_API_KEY=your_groq_api_key

SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_JWT_SECRET=your_supabase_jwt_secret

SENTENCE_TRANSFORMER_MODEL=varsha100704/ats-scorer-mpnet
```

**Important:** Never upload your `.env` file or API keys to GitHub.

### 5. Configure the Fine-Tuned MPNet Model

The fine-tuned MPNet model is hosted at https://huggingface.co/varsha100704/ats-scorer-mpnet.

Download or obtain the model separately and configure its local path using `SENTENCE_TRANSFORMER_MODEL`.

### 6. Run the Backend

Open the first terminal:

```bash
uvicorn backend.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Run the Frontend

Open a second terminal from the project root:

```bash
streamlit run frontend/services/streamlit_app.py
```

The application will open in your browser.

## ATS Scoring Components

The application evaluates resumes using five components:

| Component                  | Maximum Score |
| -------------------------- | ------------: |
| Formatting                 |            20 |
| Keywords & Skills          |            25 |
| Content Quality            |            25 |
| Skill Validation           |            15 |
| ATS Compatibility          |            15 |
| **Total Component Points** |       **100** |

The overall ATS score uses a weighted scoring formula based on keywords, content quality, formatting, and ATS compatibility. Skill validation is displayed separately.

## Application Workflow

1. Upload your resume.
2. Enter the target job description.
3. The system extracts resume information and skills.
4. The resume is compared with job requirements.
5. Semantic matching identifies relevant skills and keywords.
6. The scoring engine calculates the ATS score.
7. The application displays strengths, critical issues, missing skills, and improvement recommendations.
8. Download the generated analysis report.

## Future Improvements

- Improve resume scoring accuracy.
- Expand support for different job roles.
- Enhance skill extraction and semantic matching.
- Add more resume templates and improvement suggestions.
- Improve deployment and model hosting.

## Author

**Varsha Rajbhar**

B.Tech – Computer Science (Artificial Intelligence)

Interested in Data Science, Machine Learning, and AI-powered applications.
