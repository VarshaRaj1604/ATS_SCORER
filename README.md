# ATS Resume Analyzer

An AI-powered resume analysis application that evaluates resumes against job descriptions, identifies skill gaps, and provides actionable recommendations to improve ATS compatibility.

## Overview

ATS Resume Analyzer helps job seekers understand how well their resumes match specific job descriptions.

The application combines Natural Language Processing (NLP), Machine Learning, semantic similarity, and Large Language Models (LLMs) to analyze resume content, extract skills, compare job requirements, and generate personalized feedback.

It uses **FastAPI** for backend services, **Streamlit** for the user interface, and an ONNX-optimized MiniLM model for semantic embeddings.

## Key Features

- **ATS Score Analysis:** Evaluates resumes using five weighted scoring components.
- **Resume Parsing:** Extracts information from PDF and DOCX resumes.
- **Job Description Matching:** Compares resume content against job requirements.
- **Skill Validation:** Evaluates skills using supporting resume evidence.
- **Skill Gap Analysis:** Identifies missing skills and keywords.
- **Semantic Similarity:** Uses the MiniLM sentence embedding model with ONNX Runtime.
- **AI-Powered Feedback:** Generates resume improvement suggestions using Groq.
- **Strengths & Critical Issues:** Highlights strong areas and improvement opportunities.
- **PDF Reports:** Generates downloadable analysis reports.
- **User Authentication:** Integrates Supabase authentication.
- **Analysis History:** Supports storing and retrieving previous analyses.

## Tech Stack

| Category                  | Technologies                    |
| ------------------------- | ------------------------------- |
| Programming Language      | Python                          |
| Backend                   | FastAPI                         |
| Frontend                  | Streamlit                       |
| NLP                       | spaCy                           |
| Semantic Embeddings       | Sentence Transformers MiniLM    |
| Model Optimization        | ONNX Runtime                    |
| Tokenization              | Hugging Face Transformers       |
| LLM Integration           | Groq API                        |
| Similarity Matching       | Cosine Similarity, RapidFuzz    |
| Database & Authentication | Supabase                        |
| Resume Parsing            | pdfplumber, PyPDF2, python-docx |
| PDF Generation            | ReportLab                       |

## Semantic Embedding Model

The project uses:

**Model:** `sentence-transformers/all-MiniLM-L6-v2`

The model is exported to ONNX format and loaded through ONNX Runtime for CPU-based inference.

Model files are included in:

```text
onnx_minilm_test/
```

The ONNX implementation reduces the dependency on the heavier PyTorch-based Sentence Transformer inference pipeline.

## Project Structure

```text
ATS_SCORER/
│
├── backend/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── services/
│   │   ├── ats_scorer.py
│   │   ├── feedback_engine.py
│   │   ├── groq_parser.py
│   │   ├── jd_matcher.py
│   │   ├── onnx_embedder.py
│   │   ├── resume_analyzer.py
│   │   └── resume_parser.py
│   ├── templates/
│   └── utils/
│
├── frontend/
│   ├── assets/
│   ├── components/
│   ├── services/
│   └── views/
│
├── onnx_minilm_test/
│   ├── config.json
│   ├── model.onnx
│   ├── tokenizer.json
│   └── vocab.txt
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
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

### 4. Download the spaCy Model

```bash
python -m spacy download en_core_web_md
```

### 5. Configure Environment Variables

Create a `.env` file in the project root and configure the required credentials:

```env
GROQ_API_KEY=your_groq_api_key

SUPABASE_URL=your_supabase_url
SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_JWT_SECRET=your_supabase_jwt_secret
```

Use the credentials from your own Groq and Supabase projects.

**Important:** Never upload `.env` files, API keys, or other secrets to GitHub.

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

| Component         | Maximum Score |
| ----------------- | ------------: |
| Keywords & Skills |            25 |
| Content Quality   |            25 |
| Formatting        |            20 |
| Skill Validation  |            15 |
| ATS Compatibility |            15 |
| **Total**         |       **100** |

The overall ATS score uses the following weighted formula:

- Keywords & Skills: 35%
- Content Quality: 25%
- Formatting: 15%
- ATS Compatibility: 10%
- Skill Validation: 15%

Additional scoring adjustments may apply based on detected issues and scoring conditions.

## Application Workflow

1. Upload a resume.
2. Enter the target job description.
3. Extract resume information, skills, and keywords.
4. Compare resume content with job requirements.
5. Generate semantic embeddings using the ONNX MiniLM model.
6. Identify matching and missing skills.
7. Calculate the overall ATS score.
8. Display strengths, critical issues, and improvement recommendations.
9. Generate a downloadable analysis report.

## Future Improvements

- Improve resume scoring accuracy.
- Expand support for different job roles.
- Enhance skill extraction and evidence validation.
- Improve semantic matching.
- Optimize deployment and model resource usage.
- Add more resume improvement recommendations.

## Author

**Varsha Rajbhar**

B.Tech – Computer Science (Artificial Intelligence)

Interested in Data Science, Machine Learning, and AI-powered applications.
