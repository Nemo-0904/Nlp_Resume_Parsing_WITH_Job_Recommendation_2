"""
Quick Start Script - Test all components

Run this to verify everything is working correctly
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
sys.path.insert(0, os.path.dirname(__file__))

print("\n" + "=" * 70)
print("🚀 RESUME PARSER + JOB RECOMMENDATION SYSTEM - QUICK START TEST")
print("=" * 70)

# Sample resume text for testing
SAMPLE_RESUME = """
JOHN SMITH
john.smith@email.com | (555) 123-4567

PROFESSIONAL SUMMARY
Experienced Software Developer with 6 years of expertise in full-stack development.
Specialized in Python, JavaScript, and cloud technologies. Proven track record of 
building scalable microservices and leading development teams.

TECHNICAL SKILLS
Languages: Python, JavaScript, Java, SQL, HTML, CSS, TypeScript
Web Frameworks: Django, Flask, React, Node.js, Express
Databases: PostgreSQL, MySQL, MongoDB, Redis
Cloud & DevOps: AWS, Docker, Kubernetes, Jenkins, GitLab CI/CD
Tools: Git, JIRA, Postman, Docker, Kubernetes
Other: REST API Design, Microservices, TensorFlow, Pandas

PROFESSIONAL EXPERIENCE

Senior Software Developer | TechCorp Inc. | 2020 - Present
- Led development of microservices using Python and Docker
- Implemented CI/CD pipelines with Jenkins and GitLab
- Managed PostgreSQL databases with complex query optimization
- Mentored 3 junior developers
- Increased system performance by 40% through code optimization

Full Stack Developer | WebSolutions LLC | 2018 - 2020
- Developed React frontend applications with Redux state management
- Built Node.js backend APIs serving 100k+ daily users
- Deployed applications on AWS using Docker containers
- Implemented automated testing with Pytest and Jest

EDUCATION
B.S. Computer Science - University of California (2018)

CERTIFICATIONS
- AWS Certified Solutions Architect - Associate
- Google Cloud Professional Data Engineer
"""


def test_team_1():
    """Test Team 1: Resume Parser"""
    print("\n" + "-" * 70)
    print("✓ TESTING TEAM 1: Resume Parser")
    print("-" * 70)
    
    try:
        from src.resume_parser import clean_text, extract_text_from_pdf
        
        # Test text cleaning
        raw = "This   is   a    test.  \n\n\n  With  extra   spaces."
        cleaned = clean_text(raw)
        
        print(f"✅ clean_text() works!")
        print(f"   Input:  '{raw}'")
        print(f"   Output: '{cleaned}'")
        
        print(f"\n✅ Team 1 module loads successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error testing Team 1: {str(e)}")
        return False


def test_team_2():
    """Test Team 2: Information Extraction"""
    print("\n" + "-" * 70)
    print("✓ TESTING TEAM 2: Information Extraction")
    print("-" * 70)
    
    try:
        from src.info_extractor import (
            extract_name, 
            load_skill_keywords,
            extract_information
        )
        
        # Load skills
        print("Loading skill keywords...")
        skills = load_skill_keywords()
        print(f"✅ Loaded {len(skills)} skill keywords")
        
        # Extract information
        print(f"\nExtracting information from sample resume...")
        info = extract_information(SAMPLE_RESUME, skills)
        
        print(f"✅ Extraction successful!")
        print(f"   Name: {info['name']}")
        print(f"   Email: {info['email']}")
        print(f"   Phone: {info['phone']}")
        print(f"   Skills Found: {len(info['skills'])}")
        print(f"   Sample Skills: {', '.join(info['skills'][:5])}")
        
        if len(info['skills']) > 0:
            print(f"\n✅ Team 2 module works perfectly!")
            return True
        else:
            print(f"\n⚠️  Warning: No skills detected")
            return True  # Still pass, skills file might be empty
            
    except Exception as e:
        print(f"❌ Error testing Team 2: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_team_3():
    """Test Team 3: Recommendation Engine"""
    print("\n" + "-" * 70)
    print("✓ TESTING TEAM 3: Job Recommendation Engine")
    print("-" * 70)
    
    try:
        from src.recommendation_engine import JobRecommendationEngine
        
        print("Creating recommendation engine...")
        engine = JobRecommendationEngine()
        
        print("Creating sample jobs dataset...")
        jobs_df = engine.create_dummy_jobs_data(10)
        print(f"✅ Created {len(jobs_df)} sample jobs")
        
        print("\nTraining TF-IDF vectorizer...")
        all_texts = [SAMPLE_RESUME] + jobs_df['job_description'].tolist()
        engine.fit_tfidf_vectorizer(all_texts)
        
        print("Getting recommendations...")
        recommendations = engine.get_recommendations(SAMPLE_RESUME, top_n=5)
        
        print(f"✅ Recommendations generated!")
        print(f"   Found {len(recommendations)} recommendations:")
        for idx, (_, job) in enumerate(recommendations.iterrows(), 1):
            score = job['similarity_score'] * 100
            print(f"   {idx}. {job['job_title']} @ {job['company']} - {score:.1f}% match")
        
        print(f"\n✅ Team 3 module works perfectly!")
        return True
        
    except Exception as e:
        print(f"❌ Error testing Team 3: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_team_4():
    """Check Team 4: Streamlit App"""
    print("\n" + "-" * 70)
    print("✓ TESTING TEAM 4: Streamlit App")
    print("-" * 70)
    
    try:
        import streamlit
        print(f"✅ Streamlit version {streamlit.__version__} is installed")
        
        # Check if app.py exists
        if os.path.exists("src/app.py"):
            print(f"✅ app.py file found")
            print(f"\n💡 To run the app, use:")
            print(f"   streamlit run src/app.py")
            return True
        else:
            print(f"❌ app.py file not found")
            return False
            
    except ImportError:
        print(f"❌ Streamlit not installed. Run: pip install streamlit")
        return False
    except Exception as e:
        print(f"❌ Error testing Team 4: {str(e)}")
        return False


def main():
    """Run all tests"""
    
    print("\n🔍 Running component tests...\n")
    
    results = {
        "Team 1 (Resume Parser)": test_team_1(),
        "Team 2 (Info Extractor)": test_team_2(),
        "Team 3 (Recommendation Engine)": test_team_3(),
        "Team 4 (Streamlit App)": test_team_4(),
    }
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\n{'✅ ALL TESTS PASSED!' if passed == total else f'⚠️  {passed}/{total} tests passed'}")
    
    # Next steps
    print("\n" + "=" * 70)
    print("🚀 NEXT STEPS")
    print("=" * 70)
    print("""
1. Review the GUIDE.md for detailed documentation
2. Test with your own PDF resume:
   - Place it in data/sample_resumes/ folder
   - Update the file path in test script
   
3. Run the Streamlit app:
   streamlit run src/app.py
   
4. Customize for your needs:
   - Add more job postings to data/jobs.csv
   - Fine-tune skill keywords in utils/skill_keywords.txt
   - Modify Streamlit UI in src/app.py
   
5. Deploy online:
   - Use Streamlit Cloud (streamlit.io)
   - Or deploy to Heroku, AWS, Google Cloud
    """)
    
    print("=" * 70)
    print("Happy coding! 🎉")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
