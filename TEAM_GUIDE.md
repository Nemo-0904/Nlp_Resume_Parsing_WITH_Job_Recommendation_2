# 🎯 TEAM ASSIGNMENTS & GETTING STARTED GUIDE

## Welcome to Resume Parser + Job Recommendation System! 🚀

This document explains what each team needs to do and how to get started.

---

## 📋 Prerequisites

- Basic Python knowledge (loops, functions, classes)
- A code editor (VS Code recommended)
- Git (for version control)
- Your own resume (for testing)

---

## 👥 TEAM 1: Resume Parsing

### 📄 What You Do

**Extract text from PDF files**

### 📁 Your File

`src/resume_parser.py`

### 🎯 Main Functions

1. `extract_text_from_pdf(pdf_path)` - Opens PDF, reads text
2. `clean_text(text)` - Removes extra spaces, normalizes
3. `parse_resume(pdf_path)` - Combines both steps

### 📚 Key Concepts

- **PDF Files**: Binary documents containing text and formatting
- **pdfplumber**: Python library to extract text from PDFs
- **Text Cleaning**: Removing noise from extracted text
- **Regular Expressions**: Pattern matching (optional for advanced cleaning)

### 💻 Getting Started

1. Look at `src/resume_parser.py` - it's already implemented!
2. Run to test:
   ```bash
   python src/resume_parser.py
   ```
3. Try uploading a PDF through the Streamlit app

### 🤝 Work Deliverable

- ✅ Functions work correctly
- ✅ Handles PDF files without errors
- ✅ Cleans text properly
- ✅ Code is documented with comments

### 📖 Learn More

- pdfplumber docs: https://github.com/jsvine/pdfplumber
- Regex tutorial: https://regex101.com
- See detailed guide in `GUIDE.md`

---

## 🔍 TEAM 2: Information Extraction

### 📄 What You Do

**Extract structured information from resume text**

- Name
- Email
- Phone number
- Skills (MOST IMPORTANT!)

### 📁 Your File

`src/info_extractor.py`

### 🎯 Main Functions

1. `load_skill_keywords()` - Load skill list (2800+ skills)
2. `extract_name(text)` - Find person's name
3. `extract_email(text)` - Find email address
4. `extract_phone(text)` - Find phone number
5. `extract_skills(text, keywords)` - Find all mentioned skills
6. `extract_information(text)` - Main function

### 📚 Key Concepts

- **Regex (Regular Expressions)**: Pattern matching for emails/phones
  ```regex
  Email: \b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b
  Phone: \d{3}[-.\s]\d{3}[-.\s]\d{4}
  ```
- **String Methods**: split(), lower(), strip()
- **Keyword Matching**: Finding skill names in text using `\b` word boundaries

### 💻 Getting Started

1. Look at `src/info_extractor.py` - it's already implemented!
2. Run to test:
   ```bash
   python src/info_extractor.py
   ```
3. Try uploading a resume through Streamlit app
4. Check extracted skills in the "Extracted Data" tab

### 🤝 Work Deliverable

- ✅ Functions correctly extract name, email, phone
- ✅ Finds skills from resume text
- ✅ Returns structured JSON
- ✅ Code is documented

### 📖 Learn More

- Regex tutorial: https://www.regular-expressions.info/
- Python string methods: https://docs.python.org/3/library/stdtypes.html#string-methods
- See detailed guide in `GUIDE.md`

---

## 🎯 TEAM 3: Job Recommendation Engine

### 📄 What You Do

**Compare resume with jobs and find matches**

- Load job descriptions from CSV
- Convert text to numbers (TF-IDF)
- Calculate similarity (cosine similarity)
- Return top 5 most similar jobs

### 📁 Your File

`src/recommendation_engine.py`

### 🎯 Main Class

`JobRecommendationEngine` with methods:

1. `fit_tfidf_vectorizer(texts)` - Train the vectorizer
2. `load_jobs_dataset(csv_path)` - Load jobs from CSV
3. `get_recommendations(resume_text, top_n)` - Get recommendations

### 📚 Key Concepts

#### TF-IDF (Term Frequency - Inverse Document Frequency)

```
Score = TF(word) × IDF(word)

TF = How often word appears in document
IDF = How unique/rare the word is across documents

Example:
- "Python" appears 5 times in your resume → TF = high
- "Python" appears in 80% of job postings → IDF = low
- Result: "Python" gets moderate score

- "Kubernetes" appears 1 time in your resume → TF = low
- "Kubernetes" appears in 10% of job postings → IDF = high
- Result: "Kubernetes" gets high score (unique skill!)
```

#### Cosine Similarity

```
Measures angle between vectors (0° to 90°)
0° angle → Score 1.0 (perfect match)
90° angle → Score 0.0 (no match)

Example:
Resume vector:  [0.3, 0.2, 0.1, ...]
Job 1 vector:   [0.25, 0.18, 0.12, ...] → Similarity: 0.95 (95% match)
Job 2 vector:   [0.05, 0.03, 0.02, ...] → Similarity: 0.40 (40% match)
```

### 💻 Getting Started

1. Look at `src/recommendation_engine.py` - it's already implemented!
2. Run to test:
   ```bash
   python src/recommendation_engine.py
   ```
3. Watch job recommendations appear in Streamlit app

### 🤝 Work Deliverable

- ✅ TF-IDF vectorizer trains correctly
- ✅ Jobs load from CSV successfully
- ✅ Similarity calculations are accurate
- ✅ Returns top N jobs ranked by score
- ✅ Code is documented

### 📖 Learn More

- scikit-learn TF-IDF: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- Cosine similarity: https://en.wikipedia.org/wiki/Cosine_similarity
- See detailed guide in `GUIDE.md`

---

## 🌐 TEAM 4: Web Interface (Streamlit)

### 📄 What You Do

**Build beautiful web interface for users**

- Upload resume
- View extracted information
- See job recommendations
- Download as JSON

### 📁 Your File

`src/app.py`

### 🎯 Main Features

**Tab 1: Upload & Parse**

- File uploader widget
- Parse button
- Show success/error messages

**Tab 2: Extracted Data**

- Display name, email, phone
- Show all extracted skills
- Offer JSON download

**Tab 3: Recommendations**

- Show top 5 jobs
- Display match percentage
- Color-code matches (green/yellow/red)
- Show job descriptions

### 📚 Key Concepts

- **Streamlit Widgets**: st.file_uploader(), st.button(), st.text_input()
- **Tabs**: st.tabs() for organizing content
- **Columns**: st.columns() for layout
- **Metrics**: st.metric() for displaying statistics
- **Expanders**: st.expander() for collapsible sections

### 💻 Getting Started

1. Look at `src/app.py` - it's already implemented!
2. Run:
   ```bash
   streamlit run src/app.py
   ```
3. Open browser to `http://localhost:8501`
4. Test by uploading a resume!

### 🤝 Work Deliverable

- ✅ App runs without errors
- ✅ File upload works
- ✅ All 3 tabs work correctly
- ✅ Beautiful, user-friendly interface
- ✅ Responsive design

### 📖 Learn More

- Streamlit documentation: https://docs.streamlit.io
- Streamlit cheat sheet: https://docs.streamlit.io/library/cheatsheet
- See detailed guide in `GUIDE.md`

---

## 🧪 Testing Your Work

### Run Component Tests

```bash
python test_components.py
```

Expected output:

```
✅ PASS - Team 1 (Resume Parser)
✅ PASS - Team 2 (Info Extractor)
✅ PASS - Team 3 (Recommendation Engine)
✅ PASS - Team 4 (Streamlit App)
✅ ALL TESTS PASSED!
```

### Test Individual Module

```bash
# Test Team 1
python src/resume_parser.py

# Test Team 2
python src/info_extractor.py

# Test Team 3
python src/recommendation_engine.py

# Test Team 4
streamlit run src/app.py
```

---

## 🚀 Running the Full System

### Step 1: Activate Virtual Environment

```bash
# Windows
.\venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Step 2: Run the App

```bash
streamlit run src/app.py
```

### Step 3: Test with a Resume

1. Go to "Upload & Parse" tab
2. Upload a PDF resume
3. Click "Parse Resume"
4. Check "Extracted Data" tab
5. Get recommendations in "Recommendations" tab
6. Download JSON if needed

---

## 📊 How Data Flows Through the System

```
User uploads resume.pdf
         ↓
[TEAM 1] resume_parser.py
  - Opens PDF
  - Extracts text
  - Cleans text
         ↓
Raw resume text
         ↓
[TEAM 2] info_extractor.py
  - Finds name
  - Finds email
  - Finds phone
  - Finds skills
         ↓
Structured JSON
         ↓
[TEAM 3] recommendation_engine.py
  - Converts resume to TF-IDF vector
  - Converts jobs to TF-IDF vectors
  - Calculates similarity with each job
  - Ranks by similarity score
         ↓
Top 5 matching jobs
         ↓
[TEAM 4] app.py
  - Shows extracted info
  - Shows recommendations
  - Displays match percentages
  - Allows JSON download
         ↓
Beautiful UI!
```

---

## 📝 File Dependencies

```
app.py (TEAM 4)
  ├── imports resume_parser.py (TEAM 1)
  ├── imports info_extractor.py (TEAM 2)
  └── imports recommendation_engine.py (TEAM 3)
         ↑         ↑                      ↑
    Depends on all other teams!
```

**Important:** Make sure all 3 modules work before testing the UI!

---

## ✅ Checklist for Each Team

### Team 1 Checklist

- [ ] Read `src/resume_parser.py`
- [ ] Understand how `pdfplumber` works
- [ ] Run `python src/resume_parser.py` to test
- [ ] Try uploading a PDF through the app
- [ ] Make sure text extraction works
- [ ] Document any issues you find

### Team 2 Checklist

- [ ] Read `src/info_extractor.py`
- [ ] Understand skill keyword matching
- [ ] Run `python src/info_extractor.py` to test
- [ ] Check if 37+ skills are extracted from sample resume
- [ ] Verify email and phone extraction works
- [ ] Try with your own resume

### Team 3 Checklist

- [ ] Read `src/recommendation_engine.py`
- [ ] Understand TF-IDF and cosine similarity
- [ ] Run `python src/recommendation_engine.py` to test
- [ ] Check if job recommendations are generated
- [ ] Verify similarity scores are reasonable (0-100%)
- [ ] Test with different resumes

### Team 4 Checklist

- [ ] Read `src/app.py`
- [ ] Understand Streamlit widgets
- [ ] Run `streamlit run src/app.py`
- [ ] Test all 3 tabs
- [ ] Upload a PDF and verify it works end-to-end
- [ ] Try downloading JSON
- [ ] Make sure UI is user-friendly

---

## 🤝 Collaboration Tips

1. **Communicate**: Use shared document or Slack for progress
2. **Test Independently**: Each team tests their own module first
3. **Integration Testing**: Once all teams ready, test together
4. **Code Review**: Review each other's code
5. **Documentation**: Add comments and docstrings
6. **Version Control**: Use Git to track changes

---

## 📚 Resources for Each Team

### Team 1 Resources

- pdfplumber: https://github.com/jsvine/pdfplumber
- Python file handling: https://realpython.com/working-with-files-in-python/
- Regex guide: https://www.regular-expressions.info/

### Team 2 Resources

- Python regex: https://docs.python.org/3/library/re.html
- Email validation: https://stackoverflow.com/questions/8022530/
- Pattern matching: https://realpython.com/regex-python/

### Team 3 Resources

- scikit-learn TF-IDF: https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction
- Cosine similarity: https://en.wikipedia.org/wiki/Cosine_similarity
- Introduction to ML: https://scikit-learn.org/stable/tutorial/index.html

### Team 4 Resources

- Streamlit docs: https://docs.streamlit.io
- Streamlit gallery: https://streamlit.io/gallery
- UI/UX basics: https://www.interaction-design.org/

---

## 🎓 Learning Outcomes

After completing this project, you will:

✅ Understand how to build an end-to-end ML pipeline
✅ Know how to extract data from PDF files
✅ Understand TF-IDF and similarity calculations
✅ Be able to build web applications with Streamlit
✅ Know how to work effectively in teams
✅ Have a portfolio project to show employers!

---

## 🚀 Next Steps After Completion

1. **Deploy**: Put your app on Streamlit Cloud or AWS
2. **Enhance**: Add skill gap analysis, resume scoring, etc.
3. **Scale**: Use real job APIs (LinkedIn, Indeed)
4. **Portfolio**: Add to your GitHub portfolio
5. **Interview**: Great project to discuss in job interviews!

---

## 📞 Getting Help

1. **Check code comments** - Each function is documented
2. **Run test script** - `python test_components.py`
3. **Read GUIDE.md** - Detailed explanations for everything
4. **Look at examples** - Bottom of each module file has examples
5. **Check error messages** - Usually tells you what's wrong

---

## 🎉 You've Got This!

This is a complete, working system. All the code is already written and tested.

Your job is to:

1. ✅ Understand how it works
2. ✅ Test each component
3. ✅ Run the full system
4. ✅ Customize it for your needs
5. ✅ Deploy it!

**Let's build something awesome together!** 🚀

---

**Questions? See GUIDE.md or check code comments!**
