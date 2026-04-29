# 📚 Resume Parser + Job Recommendation System

## Complete Step-by-Step Implementation Guide

---

## 🎯 Project Overview

This is a **beginner-friendly mini-project** that teaches you:

- **PDF Processing**: How to read and extract text from PDF files
- **Text Processing**: How to clean and structure unstructured text data
- **Machine Learning**: How to use TF-IDF and cosine similarity for recommendations
- **Web Development**: How to build a user-friendly interface with Streamlit

### What You'll Build

```
Resume (PDF)
    ↓
[TEAM 1] Parse PDF → Extract raw text
    ↓
[TEAM 2] Extract Information → Find name, email, skills
    ↓
[TEAM 3] Recommendation Engine → Compare with job descriptions
    ↓
[TEAM 4] Web UI → Beautiful Streamlit interface
    ↓
User sees top 5 matching jobs! 🎉
```

---

## 👥 Team Structure & Responsibilities

### 👤 TEAM 1: Resume Parsing (resume_parser.py)

**What they do:**

- Read PDF files using `pdfplumber`
- Extract text from all pages
- Clean and normalize the text

**Key Functions:**

- `extract_text_from_pdf(pdf_path)` - Opens PDF and extracts text
- `clean_text(text)` - Removes extra spaces, normalizes line breaks
- `parse_resume(pdf_path)` - Main function combining both steps

**How to Use:**

```python
from src.resume_parser import parse_resume

result = parse_resume("my_resume.pdf")
print(result['cleaned_text'])  # See cleaned resume text
```

---

### 👤 TEAM 2: Information Extraction (info_extractor.py)

**What they do:**

- Extract structured information from resume text
- Identify name, email, phone number
- Find all skills mentioned in resume

**Key Functions:**

- `load_skill_keywords()` - Load list of tech skills
- `extract_name(text)` - Find person's name
- `extract_email(text)` - Find email address
- `extract_skills(text, skill_keywords)` - Find all mentioned skills
- `extract_information(text)` - Main function that extracts everything

**How to Use:**

```python
from src.info_extractor import extract_information, load_skill_keywords

skills = load_skill_keywords()
info = extract_information(resume_text, skills)
print(info['skills'])  # List of found skills
print(info['email'])   # Extracted email
```

---

### 👤 TEAM 3: Job Recommendation Engine (recommendation_engine.py)

**What they do:**

- Load job descriptions from CSV
- Convert text to numbers using TF-IDF
- Calculate similarity between resume and jobs
- Return top N most similar jobs

**Key Concepts:**

#### TF-IDF (Term Frequency-Inverse Document Frequency)

```
TF-IDF Score = TF(word) × IDF(word)

TF (Term Frequency): How often does word appear in document?
  - "Python" appears 5 times in resume
  - Document has 100 words
  - TF = 5/100 = 0.05

IDF (Inverse Document Frequency): How unique is this word?
  - "Python" appears in 50 out of 100 job postings
  - IDF = log(100/50) = 0.301
  - Common word = low IDF
  - Rare word = high IDF

Result: Unique words get higher scores!
```

#### Cosine Similarity

```
Cosine Similarity = (Resume Vector · Job Vector) / (||Resume Vector|| × ||Job Vector||)

Range: 0 (no match) to 1 (perfect match)
0.8+ = Excellent match
0.6-0.8 = Good match
0.4-0.6 = Moderate match
<0.4 = Weak match
```

**Key Classes:**

- `JobRecommendationEngine` - Main class for recommendations

**Key Methods:**

- `fit_tfidf_vectorizer(texts)` - Train the vectorizer
- `load_jobs_dataset(csv_path)` - Load jobs from CSV
- `create_dummy_jobs_data()` - Create sample jobs for testing
- `get_recommendations(resume_text, top_n=5)` - Get recommendations

**How to Use:**

```python
from src.recommendation_engine import JobRecommendationEngine

engine = JobRecommendationEngine()
jobs_df = engine.load_jobs_dataset("data/jobs.csv")

# Convert all texts to TF-IDF vectors
all_texts = [resume_text] + jobs_df['job_description'].tolist()
engine.fit_tfidf_vectorizer(all_texts)

# Get top 5 recommendations
recommendations = engine.get_recommendations(resume_text, top_n=5)
print(recommendations[['job_title', 'company', 'similarity_score']])
```

---

### 👤 TEAM 4: Web UI (app.py)

**What they do:**

- Build Streamlit web interface
- Handle file uploads
- Display extracted information
- Show recommendations with nice formatting

**Key Features:**

- 📤 Upload resume PDF
- 📊 View extracted data
- 🎯 See job recommendations
- 📥 Download as JSON

**How to Run:**

```bash
streamlit run src/app.py
```

Then open browser to: `http://localhost:8501`

---

## 🚀 Quick Start Guide

### Step 1: Installation

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Or activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Test Each Team's Code

**Test Team 1 (Resume Parsing):**

```bash
python src/resume_parser.py
```

**Test Team 2 (Information Extraction):**

```bash
python src/info_extractor.py
```

**Test Team 3 (Recommendation Engine):**

```bash
python src/recommendation_engine.py
```

### Step 3: Run the Web App

```bash
streamlit run src/app.py
```

### Step 4: Upload a Resume

1. Open the app in your browser
2. Go to "Upload & Parse" tab
3. Upload a PDF resume (or create a test PDF)
4. Click "Parse Resume"
5. Check extracted information in "Extracted Data" tab
6. Get recommendations in "Recommendations" tab

---

## 📁 Project File Structure Explained

```
resume_parsing_job/
│
├── data/                          # Data storage
│   ├── jobs.csv                   # 15 sample job postings
│   └── sample_resumes/            # Place your test resumes here
│
├── src/                           # Main source code
│   ├── __init__.py               # Makes src a Python package
│   ├── resume_parser.py          # TEAM 1: PDF parsing
│   ├── info_extractor.py         # TEAM 2: Information extraction
│   ├── recommendation_engine.py  # TEAM 3: Job matching
│   └── app.py                    # TEAM 4: Streamlit UI
│
├── utils/                         # Utility files
│   ├── config.py                 # Configuration constants
│   └── skill_keywords.txt        # List of 500+ tech skills
│
├── models/                        # Saved ML models
│   └── tfidf_model.pkl           # Trained TF-IDF vectorizer
│
├── output/                        # Results & outputs
│   └── extracted_data/           # JSON files of extracted info
│
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
├── README.md                      # Project description
└── GUIDE.md                       # This file!
```

---

## 🔍 How Each Module Works (Step-by-Step)

### Module 1: Resume Parser Flow

```
1. User uploads "resume.pdf"
              ↓
2. pdfplumber.open("resume.pdf") opens the PDF
              ↓
3. For each page in PDF:
   - Extract text using page.extract_text()
   - Concatenate with other pages
              ↓
4. Clean the text:
   - Remove extra spaces
   - Normalize line breaks
   - Remove special characters
              ↓
5. Return cleaned text
```

**Example:**

```
Raw text:
"NAME:    John    Smith
SKILLS:  Python,  Java,    SQL"

Cleaned text:
"NAME: John Smith
SKILLS: Python, Java, SQL"
```

---

### Module 2: Information Extraction Flow

```
1. Receive cleaned resume text
              ↓
2. Extract Name:
   - Look at first few lines
   - Find line with 2-4 capitalized words
   - That's probably the name!
              ↓
3. Extract Email:
   - Use regex pattern to find email format
   - Regex: username@domain.com
              ↓
4. Extract Phone:
   - Try different phone formats
   - (123) 456-7890 or 123-456-7890
              ↓
5. Extract Skills:
   - Load list of 500+ tech skills
   - Search for each skill in resume text
   - Return all found skills (sorted)
              ↓
6. Return JSON:
{
  "name": "John Smith",
  "email": "john@email.com",
  "phone": "(123) 456-7890",
  "skills": ["python", "java", "sql", ...],
  "total_characters": 3542
}
```

---

### Module 3: Recommendation Engine Flow

```
1. Load jobs dataset from CSV
   - Each job has: title, company, description
   - We have ~15 sample jobs
              ↓
2. Prepare texts for TF-IDF:
   - Combine resume + all job descriptions
   - Total: 1 resume + 15 jobs = 16 documents
              ↓
3. Train TF-IDF Vectorizer:
   - Convert each document to vector of numbers
   - Each number represents importance of a word
   - Creates vector of ~1000 features (top words)
              ↓
4. For recommendation:
   - Convert resume to vector: [0.1, 0.05, ..., 0.2]
   - Convert each job to vector: [0.15, 0.08, ..., 0.1]
              ↓
5. Calculate Cosine Similarity:
   - For each job, calculate: dot product / magnitudes
   - Result: 0.0 to 1.0 (similarity score)
              ↓
6. Rank and return:
   - Sort jobs by similarity score
   - Return top 5 with highest scores
              ↓
7. Result:
Job 1: Senior Python Developer - 0.85 (85% match)
Job 2: Full Stack Developer - 0.72 (72% match)
Job 3: Data Scientist - 0.68 (68% match)
...
```

---

### Module 4: Streamlit UI Flow

```
User opens app.py
        ↓
Streamlit renders 3 tabs
        ↓
TAB 1: Upload & Parse
  - User uploads PDF
  - Click "Parse Resume" button
  - Call resume_parser.parse_resume()
  - Show success message
        ↓
TAB 2: Extracted Data
  - Call info_extractor.extract_information()
  - Show name, email, phone, skills
  - Display as nice cards and buttons
  - Offer JSON download
        ↓
TAB 3: Recommendations
  - Load jobs from CSV
  - Create engine
  - Train TF-IDF
  - Get recommendations
  - Show as expandable cards with match %
  - Color code based on similarity (🟢/🟡/🔴)
```

---

## 💡 Key Concepts Explained

### 1. What is PDF Parsing?

**PDF** = Portable Document Format

- Contains both text and formatting information
- We use `pdfplumber` library to extract text
- Some PDFs are scanned images (text not extractable)

### 2. What is Regex?

**Regex** = Regular Expression

- Pattern matching tool for text
- Used to find emails: `\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b`
- Used to find phone: `\d{3}[-.\s]\d{3}[-.\s]\d{4}`

### 3. What is TF-IDF?

- Converts text to numbers
- TF = How often word appears in document
- IDF = How unique the word is across documents
- TF-IDF = Importance score (unique words get higher scores)

### 4. What is Cosine Similarity?

- Measures angle between two vectors
- If angle is small → vectors are similar → high score
- If angle is large → vectors are different → low score
- Range: 0 (no match) to 1 (perfect match)

### 5. Why Streamlit?

- Simple Python-based web framework
- Write web apps without knowing HTML/CSS/JavaScript
- Hot reload (changes instantly)
- Perfect for data science projects

---

## 🐛 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'pdfplumber'"

**Solution:** Install dependencies

```bash
pip install -r requirements.txt
```

### Issue: "PDF is scanned image, cannot extract text"

**Solution:** Some PDFs are image-based. Use OCR library (tesseract)

```bash
pip install pytesseract
# On Windows, also install tesseract exe
```

### Issue: "Skills not being detected"

**Solution:**

1. Make sure skill keywords are loaded: `load_skill_keywords()`
2. Check if resume uses exact keyword names (e.g., "Python" not "py")
3. Add more skills to `utils/skill_keywords.txt`

### Issue: "Streamlit app won't start"

**Solution:**

```bash
# Make sure you're in the correct directory
cd d:\Projects\resume_parsing_job

# Activate venv
.\venv\Scripts\activate

# Run app
streamlit run src/app.py
```

### Issue: "Recommendation scores all very low"

**Solution:**

1. Lower the similarity threshold in sidebar
2. Add more keywords to your resume
3. Check if jobs.csv is loaded correctly
4. Try with more samples jobs

---

## 📊 Understanding the Recommendations

### Match Quality Interpretation

| Score  | Quality      | Action                         |
| ------ | ------------ | ------------------------------ |
| 80%+   | 🟢 Excellent | Apply immediately!             |
| 60-80% | 🟡 Good      | Definitely apply               |
| 40-60% | 🔵 Moderate  | Consider applying, skill gaps  |
| <40%   | 🔴 Weak      | Entry-level, good for learning |

### Why might a match be low?

1. **Different tech stack** - Resume has Python, job wants Java
2. **Experience level** - Job requires senior, you're junior
3. **Industry different** - Resume: Web dev, Job: Game dev
4. **Missing keywords** - Resume doesn't mention required tech

### How to improve matches?

1. **Add more skills** to your resume
2. **Use standard keywords** (not abbreviations)
3. **Mention experience levels** (junior, mid-level, senior)
4. **Quantify achievements** ("5+ years Python experience")

---

## 🎓 Learning Outcomes

After completing this project, you'll understand:

### ✅ Python Skills

- File I/O and working with PDFs
- Regular expressions (regex)
- Working with dictionaries and lists
- JSON data format
- Object-oriented programming (classes)

### ✅ Data Science Skills

- Text preprocessing and cleaning
- TF-IDF vectorization
- Cosine similarity calculation
- Feature extraction
- ML pipeline building

### ✅ Web Development Skills

- Building web applications with Streamlit
- User interface design basics
- File upload handling
- Data visualization

### ✅ Software Engineering Skills

- Project structure and organization
- Code modularity and reusability
- Error handling
- Testing individual components

---

## 🚀 Next Steps / Enhancements

### Easy (Good for beginners)

1. Add skill gap analysis
   - Show which skills the job needs that you don't have
2. Add resume scoring
   - Rate resume quality (0-100)
   - Suggest improvements

3. Highlight matched keywords
   - Show which words matched between resume and job

### Medium (Good for intermediate)

1. Save to database
   - Use SQLite to save extracted resumes
   - Compare multiple resumes

2. Add NLP features
   - Extract education, experience sections
   - Detect job titles mentioned

3. Add caching
   - Cache TF-IDF model to speed up recommendations
   - Remember previous uploads

### Hard (Good for advanced)

1. Use advanced ML
   - Word embeddings (Word2Vec, GloVe)
   - Transformer models (BERT)
   - Deep learning neural networks

2. Deploy to cloud
   - Heroku, AWS, Google Cloud
   - Scale to handle many users

3. Add user accounts
   - User registration and login
   - Save favorite jobs
   - Job alerts

---

## 📚 Additional Resources

### Libraries Used

1. **pdfplumber** - PDF text extraction
2. **pandas** - Data manipulation
3. **numpy** - Numerical operations
4. **scikit-learn** - Machine learning
5. **streamlit** - Web framework
6. **nltk** - Natural language processing (optional)

### Learning Resources

- Streamlit Docs: https://docs.streamlit.io
- Scikit-learn Docs: https://scikit-learn.org
- PDF Processing: https://github.com/jsvine/pdfplumber
- Regex Tutorial: https://regex101.com

---

## 📝 Troubleshooting Checklist

Before asking for help, verify:

- [ ] All dependencies installed (`pip list` shows all packages)
- [ ] Virtual environment activated (prompt shows `(venv)`)
- [ ] Working directory correct (`pwd` or `cd d:\Projects\resume_parsing_job`)
- [ ] Sample resume is a proper PDF (not scanned image)
- [ ] No special characters in file paths
- [ ] Skill keywords file loaded (`utils/skill_keywords.txt` exists)
- [ ] Jobs CSV file exists (`data/jobs.csv`)
- [ ] No Python syntax errors (Python 3.8+ required)

---

## 🎉 Congratulations!

You now have a fully functional Resume Parser + Job Recommendation System!

**What you've learned:**

- How to build an end-to-end ML pipeline
- How to process PDFs and extract text
- How to use TF-IDF and cosine similarity
- How to build a web interface with Streamlit
- How to work as a team on a software project

**Next, you could:**

- Deploy it online
- Add more features
- Make it work with real job APIs
- Train a deep learning model
- Build a job application tracker

---

## 📞 Support

If you have questions:

1. Check the code comments (each function has docstrings)
2. Look at the example code at bottom of each module
3. Check Streamlit documentation
4. Try running the test code in each module (`if __name__ == "__main__"`)

**Happy coding! 🚀**
