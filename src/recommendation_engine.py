import pandas as pd
import numpy as np
import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class JobRecommendationEngine:

    def __init__(self):
        self.vectorizer = None
        self.jobs_df = None
        self.tfidf_matrix = None

    # ─────────────────────────────────────────────
    # LOAD JOB DATASET
    # ─────────────────────────────────────────────
    def load_jobs_dataset(self, csv_path):
        try:
            self.jobs_df = pd.read_csv(csv_path)

            # Normalize column names
            col_map = {}
            if 'title' in self.jobs_df.columns:
                col_map['title'] = 'job_title'
            if 'description' in self.jobs_df.columns:
                col_map['description'] = 'job_description'

            if col_map:
                self.jobs_df.rename(columns=col_map, inplace=True)

            # Ensure required columns exist
            if 'job_title' not in self.jobs_df.columns:
                raise ValueError("Missing column: job_title")
            if 'job_description' not in self.jobs_df.columns:
                raise ValueError("Missing column: job_description")

            if 'company' not in self.jobs_df.columns:
                self.jobs_df['company'] = "Unknown"

            if 'required_skills' not in self.jobs_df.columns:
                self.jobs_df['required_skills'] = ""

            # Clean data
            self.jobs_df = self.jobs_df.dropna(subset=['job_description'])
            self.jobs_df = self.jobs_df[self.jobs_df['job_description'].str.strip() != ""]
            self.jobs_df.reset_index(drop=True, inplace=True)

            # Combine description + skills
            self.jobs_df['combined_text'] = (
                self.jobs_df['job_description'].fillna("") + " " +
                self.jobs_df['required_skills'].fillna("")
            ).str.lower()

            print(f"✅ Loaded {len(self.jobs_df)} jobs")

            return self.jobs_df

        except Exception as e:
            print(f"❌ Error loading dataset: {e}")
            return None

    # ─────────────────────────────────────────────
    # CREATE DUMMY DATA (Fallback)
    # ─────────────────────────────────────────────
    def create_dummy_jobs_data(self, num_jobs=10):

        data = [
            {
                "job_title": "Data Scientist",
                "company": "AI Labs",
                "job_description": "Python machine learning pandas numpy SQL",
                "required_skills": "python,ml,pandas,sql"
            },
            {
                "job_title": "Frontend Developer",
                "company": "WebWorks",
                "job_description": "React JavaScript HTML CSS",
                "required_skills": "react,javascript,css"
            },
            {
                "job_title": "Backend Developer",
                "company": "TechCore",
                "job_description": "Python Django Flask REST API SQL",
                "required_skills": "python,django,sql"
            }
        ]

        self.jobs_df = pd.DataFrame(data)

        self.jobs_df['combined_text'] = (
            self.jobs_df['job_description'] + " " +
            self.jobs_df['required_skills']
        ).str.lower()

        return self.jobs_df

    # ─────────────────────────────────────────────
    # TRAIN TF-IDF
    # ─────────────────────────────────────────────
    def fit_tfidf_vectorizer(self, texts, max_features=1000):

        self.vectorizer = TfidfVectorizer(
            max_features=max_features,
            stop_words='english',
            lowercase=True,
            max_df=0.95
        )

        self.vectorizer.fit(texts)

        # Precompute job vectors
        self.tfidf_matrix = self.vectorizer.transform(self.jobs_df['combined_text'])

        return self.vectorizer

    # ─────────────────────────────────────────────
    # GET RECOMMENDATIONS
    # ─────────────────────────────────────────────
    def get_recommendations(self, resume_text, extracted_info=None, top_n=5, threshold=0.0):
        """
        Generates job recommendations based on the resume text.
        If extracted_info is provided, it boosts specific sections (like Job Titles).
        """
        if self.jobs_df is None or self.vectorizer is None:
            print("❌ Engine not initialized")
            return None

        if not resume_text.strip():
            print("❌ Empty resume text")
            return None

        # --- SECTION BOOSTING LOGIC ---
        if extracted_info:
            # 1. Extract core identifiers
            roles = [exp.get('role', '') for exp in extracted_info.get('experience', []) if isinstance(exp, dict) and exp.get('role') != 'Not Found']
            skills = extracted_info.get('skills', [])
            
            # 2. Construct a "Boosted" search query
            # We repeat the Job Titles 3 times to give them more 'weight' in the TF-IDF calculation
            boosted_text = resume_text + " " + " ".join(roles * 3) + " " + " ".join(skills)
            resume_text = boosted_text

        resume_text = resume_text.lower()

        resume_vector = self.vectorizer.transform([resume_text])

        similarities = cosine_similarity(resume_vector, self.tfidf_matrix)[0]

        results_df = self.jobs_df.copy()
        results_df['similarity_score'] = similarities

        results_df = results_df[results_df['similarity_score'] >= threshold]
        results_df = results_df.sort_values(
            by='similarity_score', ascending=False
        )

        return results_df.head(top_n)

    # ─────────────────────────────────────────────
    # SAVE MODEL
    # ─────────────────────────────────────────────
    def save_model(self, path):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                pickle.dump(self.vectorizer, f)
            return True
        except Exception as e:
            print(f"❌ Save error: {e}")
            return False

    # ─────────────────────────────────────────────
    # LOAD MODEL
    # ─────────────────────────────────────────────
    def load_model(self, path):
        try:
            with open(path, "rb") as f:
                self.vectorizer = pickle.load(f)
            return True
        except Exception as e:
            print(f"❌ Load error: {e}")
            return False


# ─────────────────────────────────────────────
# TEST
# ─────────────────────────────────────────────
if __name__ == "__main__":

    engine = JobRecommendationEngine()

    # Load dataset (replace path if needed)
    engine.load_jobs_dataset("indeed_data.csv")

    # Sample structured resume input
    resume_text = "python machine learning pandas sql data analysis"

    # Train
    all_texts = [resume_text] + engine.jobs_df['combined_text'].tolist()
    engine.fit_tfidf_vectorizer(all_texts)

    # Recommend
    recs = engine.get_recommendations(resume_text)

    print("\nTop Recommendations:\n")

    if recs is not None:
        for _, row in recs.iterrows():
            print(f"{row['job_title']} | {row['company']} | Score: {row['similarity_score']:.2f}")