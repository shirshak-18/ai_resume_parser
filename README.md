# AI Resume Parser & Candidate Ranking System

An AI-powered Resume Parser and Candidate Ranking System built using Python, Groq LLMs, Pydantic, and document parsing libraries.

The application extracts structured candidate information from resumes, parses job descriptions, evaluates candidate-job fit, and ranks applicants based on skills, education, and experience requirements.

---

## Features

- Parse resumes from PDF and DOCX files
- Extract structured candidate information using LLMs
- Parse job descriptions into a structured format
- Match candidates against job requirements
- Generate candidate-job fit scores
- Rank candidates based on relevance
- Identify matching and missing skills
- Support evaluation of multiple resumes

---

## Tech Stack

- Python 3.10
- Groq API (LLM)
- Pydantic
- PyPDF2
- python-docx
- python-dotenv
- uv

---

## Project Architecture

```text
resume_parser/
│
├── main.py                # Application entry point
├── resume_parser.py       # Resume parsing and candidate matching logic
├── pyproject.toml         # Project configuration and dependencies
├── uv.lock                # Dependency lock file
├── README.md              # Project documentation
├── .gitignore             # Git ignore rules
└── .python-version        # Python version specification
```

### Runtime Input Structure

Before running the application, create the following files and folders:

```text
project_root/
│
├── resumes/
│   ├── candidate1.pdf
│   ├── candidate2.pdf
│   └── candidate3.docx
│
├── jd.txt
│
└── resume_parser/
    ├── main.py
    ├── resume_parser.py
    └── ...
```

- `resumes/` contains candidate resumes.
- `jd.txt` contains the job description to evaluate candidates against.

> Note: The `resumes/` directory and resume files are not included in this repository to avoid sharing personal information.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/shirshak-18/ai_resume_parser.git
cd ai_resume_parser
```

Create a virtual environment:

```bash
uv venv --python 3.10.12
```

Activate it:

### Linux/macOS

```bash
source .venv/bin/activate
```

### Windows

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
uv sync
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

---

## Usage

1. Create a `resumes/` directory.
2. Place candidate resumes (`.pdf` or `.docx`) inside it.
3. Create a `jd.txt` file containing the job description.
4. Run:

```bash
python main.py
```

The application will:

1. Parse the job description
2. Parse candidate resumes
3. Extract structured candidate information
4. Evaluate candidate-job fit
5. Generate match scores
6. Rank candidates from best to worst match

---

## Example Workflow

```text
Job Description
       │
       ▼
  LLM Extraction
       │
       ▼
 Structured JD
       │
       ▼
Resume Parsing
       │
       ▼
Candidate Profiles
       │
       ▼
Matching Engine
       │
       ▼
Scoring & Ranking
```

---

## Example Output

```text
Candidate: John Doe
Score: 87

Matching Skills:
- Python
- SQL
- Machine Learning

Missing Skills:
- AWS

Verdict:
Strong Match
```

---

## Challenges Solved

- Extracting structured information from unstructured resumes
- Parsing both PDF and DOCX formats
- Designing reliable prompts for LLM-based extraction
- Matching candidate skills against job requirements
- Ranking candidates automatically based on relevance
- Converting natural language job descriptions into machine-readable data

---

## Future Improvements

- Streamlit/Web dashboard
- Resume upload interface
- Batch processing of large candidate pools
- Advanced scoring algorithms
- Interview recommendation engine
- Candidate analytics and reporting

---

## Author

**Shirshak Dixit**

- GitHub: https://github.com/shirshak-18
- Portfolio: https://shirshak-18.github.io/Portfolio/
