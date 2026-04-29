# 📄 Resume Parser + Job Recommendation System

A beginner-friendly **full-stack ML project** for parsing resumes and recommending jobs using Python, scikit-learn, and Streamlit.

**Status:** ✅ Complete and Tested | Ready to Deploy | All 4 Teams' Code Working

---

## 🎯 What This Project Does

```
PDF Resume → Extract Text → Find Skills → Match with Jobs → Recommendations!
```

### Features

- ✅ **PDF Parsing**: Extract text from resume PDFs
- ✅ **Information Extraction**: Find name, email, phone, skills
- ✅ **Job Matching**: Use TF-IDF + Cosine Similarity to find relevant jobs
- ✅ **Beautiful UI**: Streamlit web interface with real-time recommendations
- ✅ **JSON Export**: Download extracted data as JSON
- ✅ **Sample Data**: 15 job postings included for testing

---

## 👥 Team Assignments & Files

| Team       | File                           | Responsibility                                |
| ---------- | ------------------------------ | --------------------------------------------- |
| **Team 1** | `src/resume_parser.py`         | Parse PDF, extract text, clean data           |
| **Team 2** | `src/info_extractor.py`        | Extract name, email, phone, skills            |
| **Team 3** | `src/recommendation_engine.py` | Job matching using TF-IDF & cosine similarity |
| **Team 4** | `src/app.py`                   | Streamlit web interface                       |

---

## 📁 Project Structure

```
resume_parsing_job/
├── data/
│   ├── jobs.csv                    # 15 sample job postings
│   └── sample_resumes/             # Place test resumes here
├── src/                            # Main source code
│   ├── __init__.py
│   ├── resume_parser.py            # TEAM 1: PDF parsing
│   ├── info_extractor.py           # TEAM 2: Info extraction
│   ├── recommendation_engine.py    # TEAM 3: Job matching
│   └── app.py                      # TEAM 4: Streamlit UI
├── utils/
│   ├── config.py                   # Configuration
│   └── skill_keywords.txt          # 2800+ tech skills
├── models/
│   └── tfidf_model.pkl             # Trained TF-IDF model
├── output/
│   └── extracted_data/             # JSON outputs
├── requirements.txt                # Python dependencies
├── test_components.py              # Component tests ✅
├── GUIDE.md                        # Detailed guide
├── README.md                       # This file
└── .gitignore
```

---

## � Quick Start

### 1. Installation

```bash
# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Test the System

```bash
# Run component tests
python test_components.py
```

Expected output: **✅ ALL TESTS PASSED!**

### 3. Run the Web App

```bash
streamlit run src/app.py
```

Then open: `http://localhost:8501`

### 4. Upload a Resume

1. Go to "Upload & Parse" tab
2. Upload a PDF resume
3. Check "Extracted Data" tab
4. Get recommendations in "Recommendations" tab

---

## 📚 Documentation

- **GUIDE.md** - Detailed step-by-step guide with explanations
- **Code Comments** - Every function has docstrings
- **test_components.py** - Example usage for each module

---

## 🔧 Technology Stack

| Technology       | Purpose                    |
| ---------------- | -------------------------- |
| **pdfplumber**   | Extract text from PDFs     |
| **pandas**       | Data manipulation          |
| **scikit-learn** | TF-IDF & cosine similarity |
| **Streamlit**    | Web interface              |
| **NLTK**         | Text processing (optional) |

---

## ✅ Component Status

- ✅ Team 1 (Resume Parser) - Tested & Working
- ✅ Team 2 (Info Extractor) - Tested & Working
- ✅ Team 3 (Recommendation Engine) - Tested & Working
- ✅ Team 4 (Streamlit App) - Tested & Working

---

## 🎓 What You'll Learn

- **PDF Processing**: How to read and extract data from PDFs
- **Text Extraction**: Cleaning and structuring unstructured text
- **Machine Learning**: TF-IDF vectorization and similarity calculations
- **Web Development**: Building interactive web apps with Streamlit
- **Teamwork**: Dividing a project into modules and collaborating

---

## 🐛 Troubleshooting

**Q: "ModuleNotFoundError: No module named..."**
A: Run `pip install -r requirements.txt`

**Q: "PDF returns empty text"**
A: Some PDFs are scanned images. Use `pytesseract` for OCR.

**Q: "Skills not being detected"**
A: Check if resume uses exact keywords. Look at `utils/skill_keywords.txt`

**Q: "Recommendation scores very low"**
A: Lower the similarity threshold in app sidebar, or add more keywords to resume.

---

## 📞 Support

- See **GUIDE.md** for detailed explanations
- Check code comments in each module
- Run `python test_components.py` to verify setup
- Each module has example code in its `if __name__ == "__main__"` section

---

## � Next Steps

1. ✅ Run `test_components.py` to verify everything works
2. ✅ Read `GUIDE.md` for detailed explanations
3. ✅ Upload your own resume and test
4. 📝 Customize job postings in `data/jobs.csv`
5. 🎨 Modify UI in `src/app.py`
6. 🌐 Deploy to Streamlit Cloud or AWS
7. 🔧 Add enhancements (skill gaps, resume scoring, etc.)

---

**Built with ❤️ by 4 students learning full-stack development**
