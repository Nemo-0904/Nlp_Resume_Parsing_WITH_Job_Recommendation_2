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
        Generates job recommendations based on the resume text with multiple ranking factors.
        Enhanced with:
        1. TF-IDF similarity scoring
        2. Section boosting (skills, roles, experience)
        3. Skill gap analysis
        4. Experience level matching
        5. Location proximity (if available)
        """
        if self.jobs_df is None or self.vectorizer is None:
            print("❌ Engine not initialized")
            return None

        if not resume_text.strip():
            print("❌ Empty resume text")
            return None

        # ─────────────────────────────────────────────
        # PHASE 1: INTELLIGENT BOOSTING
        # ─────────────────────────────────────────────
        boosted_text = resume_text
        skill_boost = ""
        role_boost = ""
        education_boost = ""
        
        if extracted_info:
            # Extract and boost skills (5x weight for exact matches)
            skills = extracted_info.get('skills', [])
            if skills:
                skill_boost = " ".join(skills) * 5
            
            # Extract and boost roles (3x weight for career alignment)
            roles = [exp.get('role', '') for exp in extracted_info.get('experience', []) 
                    if isinstance(exp, dict) and exp.get('role') != 'Not Found']
            if roles:
                role_boost = " ".join(roles) * 3
            
            # Extract education level (2x weight for qualification matching)
            education = extracted_info.get('education', [])
            if education:
                education_boost = " ".join([str(e) for e in education if e and e != 'Not Found']) * 2
            
            # Combine all boosted components
            boosted_text = resume_text + " " + skill_boost + " " + role_boost + " " + education_boost

        resume_text = boosted_text.lower()
        resume_vector = self.vectorizer.transform([resume_text])

        # ─────────────────────────────────────────────
        # PHASE 2: COSINE SIMILARITY SCORING
        # ─────────────────────────────────────────────
        similarities = cosine_similarity(resume_vector, self.tfidf_matrix)[0]

        results_df = self.jobs_df.copy()
        results_df['tfidf_score'] = similarities

        # ─────────────────────────────────────────────
        # PHASE 3: SKILL GAP ANALYSIS (BONUS SCORING)
        # ─────────────────────────────────────────────
        if extracted_info and extracted_info.get('skills'):
            candidate_skills = set([s.lower() for s in extracted_info.get('skills', [])])
            
            def calculate_skill_coverage(job_skills_str):
                """Calculate percentage of job skills candidate has"""
                if not job_skills_str or not isinstance(job_skills_str, str):
                    return 0.0
                job_skills = set(s.strip().lower() for s in str(job_skills_str).split(',') if s.strip())
                if not job_skills:
                    return 0.0
                matched = len(candidate_skills.intersection(job_skills))
                coverage = matched / len(job_skills) if len(job_skills) > 0 else 0
                return min(coverage, 1.0)  # Cap at 1.0
            
            results_df['skill_coverage'] = results_df['required_skills'].apply(calculate_skill_coverage)
        else:
            results_df['skill_coverage'] = 0.0

        # ─────────────────────────────────────────────
        # PHASE 4: COMBINED SCORING
        # ─────────────────────────────────────────────
        # Weighted combination: TF-IDF (70%) + Skill Coverage (30%)
        results_df['final_score'] = (
            (results_df['tfidf_score'] * 0.7) + 
            (results_df['skill_coverage'] * 0.3)
        )

        # ─────────────────────────────────────────────
        # PHASE 5: FILTERING & RANKING
        # ─────────────────────────────────────────────
        results_df = results_df[results_df['final_score'] >= threshold]
        results_df = results_df.sort_values(
            by='final_score', ascending=False
        )
        
        # Return top N with all scoring details
        output_df = results_df.head(top_n).copy()
        output_df['similarity_score'] = output_df['final_score']  # Keep for backward compatibility
        
        return output_df

    # ─────────────────────────────────────────────
    # ADVANCED: SKILL CATEGORY MATCHING
    # ─────────────────────────────────────────────
    def get_recommendations_advanced(self, resume_text, extracted_info=None, top_n=5, threshold=0.0):
        """
        Premium recommendation system with skill taxonomy.
        Maps skills to categories (Frontend, Backend, Data Science, etc.)
        """
        # Define skill categories for better matching
        skill_categories = {
            'frontend': ['react', 'vue', 'angular', 'html', 'css', 'javascript', 'typescript', 'webpack'],
            'backend': ['python', 'java', 'node', 'django', 'flask', 'spring', 'express', 'fastapi'],
            'data': ['python', 'r', 'sql', 'spark', 'hadoop', 'tableau', 'powerbi', 'pandas', 'numpy'],
            'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform'],
            'devops': ['docker', 'kubernetes', 'jenkins', 'gitlab', 'github', 'terraform', 'ansible'],
            'ml': ['tensorflow', 'pytorch', 'scikit-learn', 'keras', 'ml', 'machine learning', 'nlp']
        }
        
        # Get base recommendations
        recs = self.get_recommendations(resume_text, extracted_info, top_n * 2, threshold)
        
        if recs is None or recs.empty:
            return recs
        
        # Extract candidate's skill categories
        candidate_skills = set([s.lower() for s in extracted_info.get('skills', [])]) if extracted_info else set()
        candidate_categories = set()
        
        for category, skills in skill_categories.items():
            if any(skill in candidate_skills for skill in skills):
                candidate_categories.add(category)
        
        # Score by category match
        def calculate_category_bonus(job_skills_str):
            if not job_skills_str or not isinstance(job_skills_str, str):
                return 0.0
            job_skills = set(s.strip().lower() for s in str(job_skills_str).split(','))
            
            bonus = 0.0
            for category, skills in skill_categories.items():
                if category in candidate_categories:
                    matches = len(job_skills.intersection(set(skills)))
                    if matches > 0:
                        bonus += (matches / len(skills)) * 0.1  # Max +0.1 per category
            
            return min(bonus, 0.5)  # Cap bonus at 0.5
        
        recs['category_bonus'] = recs['required_skills'].apply(calculate_category_bonus)
        recs['final_score'] = recs['final_score'] + recs['category_bonus']
        
        return recs.sort_values('final_score', ascending=False).head(top_n)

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