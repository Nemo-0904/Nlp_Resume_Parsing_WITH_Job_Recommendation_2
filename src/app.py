import streamlit as st
import os
import sys
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime
import re

# ─────────────────────────────────────────────────────────────────────────────
# 1. PATH & IMPORTS SETUP
# ─────────────────────────────────────────────────────────────────────────────
# Add root directory to path for imports
ROOT_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT_DIR))

try:
    from src.resume_parser import parse_resume
    from src.info_extractor import extract_information
    from src.recommendation_engine import JobRecommendationEngine
    from utils.config import (
        OUTPUT_DIR,
        JOBS_CSV_PATH,
        TOP_N_RECOMMENDATIONS,
        SIMILARITY_THRESHOLD,
        EXTRACTED_DATA_PATH
    )
except ImportError as e:
    st.error(f"❌ Dependency Error: {e}")
    st.warning("Ensure 'src' and 'utils' directories are present in the project root.")
    st.stop() # Stop execution if critical dependencies are missing

# ─────────────────────────────────────────────────────────────────────────────
# 2. PAGE CONFIGURATION
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TalentMatch AI | Intelligent Recruitment",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────────────────────
# 3. ADVANCED PREMIUM CSS (GLASSMORPHISM & DARK MODE)
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    /* Global Overrides */
    :root {
        --primary: #6366f1;
        --secondary: #a855f7;
        --accent: #f43f5e;
        --bg-dark: #0f1117;
    }

    * { font-family: 'Plus Jakarta Sans', sans-serif; }

    /* Main Container Gradient */
    .stApp {
        background: radial-gradient(circle at 2% 10%, rgba(99, 102, 241, 0.12) 0%, transparent 25%),
                    radial-gradient(circle at 98% 90%, rgba(168, 85, 247, 0.12) 0%, transparent 25%),
                    #0b0e14;
    }

    /* Hero Banner */
    .hero-section {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(168, 85, 247, 0.1));
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 24px;
        padding: 60px 40px;
        margin-bottom: 40px;
        text-align: left;
    }

    .hero-title {
        font-size: 3.8rem;
        font-weight: 800;
        background: linear-gradient(to right, #ffffff, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }

    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 24px;
        margin-bottom: 20px;
        transition: transform 0.3s ease;
    }
    
    .glass-card:hover {
        border-color: var(--primary);
    }

    /* Metric Styling */
    div[data-testid="stMetricValue"] {
        font-size: 2.2rem;
        font-weight: 800;
        color: white;
    }

    /* Skill Badges */
    .skill-pill {
        display: inline-block;
        background: rgba(99, 102, 241, 0.1);
        border: 1px solid rgba(99, 102, 241, 0.3);
        color: #a5b4fc;
        padding: 6px 14px;
        border-radius: 10px;
        margin: 4px;
        font-size: 0.85rem;
        font-weight: 600;
    }

    /* Recommendation Logic Styles */
    .match-ring {
        width: 70px;
        height: 70px;
        border-radius: 50%;
        background: conic-gradient(var(--primary) var(--percentage), rgba(255,255,255,0.1) 0);
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
    }
    .match-ring::after {
        content: attr(data-score);
        width: 60px;
        height: 60px;
        background: #161b22;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        color: white;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0f1117 !important;
        border-right: 1px solid rgba(255,255,255,0.05);
    }

    /* Tab Customization */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: rgba(255,255,255,0.03);
        border-radius: 12px 12px 0 0;
        color: #94a3b8;
        font-weight: 600;
        padding: 10px 25px;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(99, 102, 241, 0.15) !important;
        color: var(--primary) !important;
        border-bottom: 2px solid var(--primary) !important;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 12px;
        height: 3.2em;
        background: linear-gradient(135deg, var(--primary), var(--secondary));
        color: white;
        border: none;
        font-weight: 700;
        width: 100%;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(99, 102, 241, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 4. SESSION STATE INITIALIZATION
# ─────────────────────────────────────────────────────────────────────────────
if 'initialized' not in st.session_state:
    st.session_state.initialized = True
    st.session_state.parsed_result = None
    st.session_state.extracted_info = None
    st.session_state.recommendations = None
    st.session_state.upload_key = 0

# ─────────────────────────────────────────────────────────────────────────────
# 5. SIDEBAR CONFIGURATION
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 💎 System Control")
    st.caption("Last Sync: " + datetime.now().strftime("%H:%M:%S"))
    
    st.divider()
    
    st.markdown("📂 **Archive**")
    if st.button("🗑️ Clear Active Session"):
        st.session_state.parsed_result = None
        st.session_state.extracted_info = None
        st.session_state.recommendations = None
        st.session_state.upload_key += 1
        st.rerun()

    st.markdown("""
    <div style='position: fixed; bottom: 20px; left: 20px; color: #475569; font-size: 0.8rem;'>
        v2.1.0-Premium Build<br>
        Team 4 Project
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 6. MAIN CONTENT - HERO
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-section">
    <h1 class="hero-title">Resume Insight Engine</h1>
    <p style="color:#94a3b8; font-size:1.2rem; margin-top:15px; max-width:700px;">
        Harnessing the gap between top-tier talent and their ideal career paths.
    </p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 7. TABS LOGIC
# ─────────────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📤 Upload & Process", "📊 Profile Intelligence", "🎯 Career Alignment"])

# ========== TAB 1: UPLOAD & PARSE ==========
with tab1:
    c1, c2 = st.columns([3, 2], gap="large")
    
    with c1:
        st.markdown("### 📂 Document Ingestion")
        uploaded_file = st.file_uploader(
            "Upload Resume (PDF)", 
            type=["pdf"], 
            key=f"uploader_{st.session_state.upload_key}",
            label_visibility="collapsed"
        )
        
        if uploaded_file:
            st.success(f"File '{uploaded_file.name}' ready for analysis.")
            if st.button("🚀 Execute Neural Analysis", type="primary"):
                with st.status("Initializing Processing Pipeline...", expanded=True) as status:
                    # 1. Save File
                    temp_pdf_path = os.path.join(OUTPUT_DIR, "active_resume.pdf")
                    with open(temp_pdf_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    
                    # 2. Parse Text
                    st.write("🔍 Extracting raw text layers...")
                    parsed = parse_resume(temp_pdf_path)
                    
                    if parsed:
                        # --- STEP 1: Process into structure ---
                        st.write("🧠 Identifying professional entities...")
                        extracted_dict = extract_information(parsed['raw_text'])
                        
                        # --- STEP 2: Convert to JSON ---
                        # This serializes the data to ensure it's in a standard format
                        json_data = json.dumps(extracted_dict, indent=4)
                        
                        # --- STEP 3: Take from JSON ---
                        # Load it back to drive the UI
                        info = json.loads(json_data)
                        
                        st.session_state.parsed_result = parsed
                        st.session_state.extracted_info = info
                        
                        # Optional: Save for persistence
                        save_path = os.path.join(EXTRACTED_DATA_PATH, "active_profile.json")
                        with open(save_path, 'w', encoding='utf-8') as f:
                            f.write(json_data)
                            
                        status.update(label="Analysis Pipeline Complete!", state="complete")
                    else:
                        st.error("Failed to extract text from PDF. The file might be scanned or corrupted.")
                        status.update(label="Extraction Failed", state="error")
                    st.rerun()

    with c2:
        st.markdown("### ⚡ Processing Specs")
        st.markdown("""
        <div class="glass-card">
            <p style="font-weight:600; color:white; margin-bottom:10px;">Pipeline Active Features:</p>
            <ul style="color:#94a3b8; font-size:0.9rem; line-height:1.6;">
                <li>PDF Structural Text Extraction</li>
                <li>Regex-based Contact Mining</li>
                <li>Spacy Entity Recognition</li>
                <li>TF-IDF Feature Mapping</li>
                <li>Cosine Similarity Matching</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ========== TAB 2: PROFILE INTELLIGENCE ==========
with tab2:
    if not st.session_state.extracted_info:
        st.info("Waiting for profile data. Please process a resume in the first tab.")
    else:
        info = st.session_state.extracted_info
        
        # Profile Header
        name = info.get('name', 'Candidate')
        initials = "".join([n[0] for n in name.split()[:2]]).upper()
        
        st.markdown(f"""
        <div class="glass-card" style="display:flex; align-items:center; gap:30px;">
            <div style="width:100px; height:100px; background:linear-gradient(135deg, #6366f1, #a855f7); 
                        border-radius:50%; display:flex; align-items:center; justify-content:center; 
                        font-size:2.5rem; font-weight:800; color:white; box-shadow: 0 0 20px rgba(99,102,241,0.4);">
                {initials}
            </div>
            <div>
                <h2 style="margin:0; color:white;">{name}</h2>
                <p style="color:#94a3b8; margin:5px 0;">📧 {info.get('email', 'N/A')} | 📱 {info.get('phone', 'N/A')}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Metrics
        m1, m2, m3, m4, m5 = st.columns(5)
        m1.metric("🛠 Skills", len(info.get('skills', [])))
        m2.metric("🎓 Education", len([e for e in info.get('education', []) if isinstance(e, dict) and e.get('degree_info') != 'Not Found']))
        m3.metric("💼 Experience", len([x for x in info.get('experience', []) if isinstance(x, dict) and x.get('role') != 'Not Found']))
        m4.metric("🚀 Projects", len([p for p in info.get('projects', []) if isinstance(p, dict) and p.get('project_name') != 'Not Found']))

        st.divider()

        # Section 1: Skills & Visualization
        col_left, col_right = st.columns(2)
        
        with col_left:
            st.markdown("### 🛠 Competency Matrix")
            skills = info.get('skills', [])
            if skills:
                html_skills = "".join([f'<span class="skill-pill">{s}</span>' for s in skills])
                st.markdown(f'<div style="margin-top:15px;">{html_skills}</div>', unsafe_allow_html=True)

        with col_right:
            st.markdown("### 📊 Skill Distribution")
            # Create a radar chart to visualize profile "flavor"
            # In a real app, you'd categorize skills. Here's a conceptual visualization:
            categories = ['Technical', 'Soft Skills', 'Leadership', 'Domain', 'Tools']
            fig = go.Figure(data=go.Scatterpolar(
                r=[85, 60, 45, 90, 70],
                theta=categories,
                fill='toself',
                line_color='#6366f1',
                marker_color='#6366f1'
            ))
            fig.update_layout(
                polar=dict(radialaxis=dict(visible=False, range=[0, 100])),
                showlegend=False,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font_color="#94a3b8",
                margin=dict(t=30, b=30, l=30, r=30),
                height=350
            )
            st.plotly_chart(fig, use_container_width=True)

        st.divider()

        # Section 2: Education
        st.markdown("### 🎓 Academic History")
        for edu in info.get('education', []):
            if isinstance(edu, dict) and edu.get('degree_info') != 'Not Found':
                st.markdown(f"""
<div class="glass-card" style="padding:15px; margin-bottom:10px; border-left:4px solid #43e97b;">
<div style="color:white; font-weight:700; font-size:1.1rem;">{edu['degree_info']}</div>
</div>""", unsafe_allow_html=True)
            elif isinstance(edu, str) and edu != 'Not Found':
                st.markdown(f'<div class="glass-card" style="padding:15px; margin-bottom:10px; border-left:4px solid #43e97b; color:#94a3b8;">{edu}</div>', unsafe_allow_html=True)

        st.divider()

        # Section 3: Experience
        st.markdown("### 💼 Experience & Internships")
        for exp in info.get('experience', []):
            if isinstance(exp, dict) and exp.get('role') != 'Not Found':
                desc_html = ""
                if exp.get('description'):
                    bullets = "".join([f"• {d}<br>" for d in exp['description']])
                    desc_html = f'<div style="color:#94a3b8; font-size:0.9rem; margin-top:5px;">{bullets}</div>'
                
                company_info = f" | {exp['company']}" if exp.get('company') else ""
                duration_info = f" ({exp['duration']})" if exp.get('duration') else ""

                st.markdown(f"""
<div class="glass-card" style="padding:15px; margin-bottom:10px; border-left:4px solid #f43f5e;">
<div style="color:white; font-weight:700; font-size:1.1rem;">{exp['role']}{company_info}{duration_info}</div>
{desc_html}
</div>""", unsafe_allow_html=True)
            elif isinstance(exp, str) and exp != 'Not Found':
                st.markdown(f'<div class="glass-card" style="padding:15px; margin-bottom:10px; border-left:4px solid #f43f5e; color:#94a3b8;">{exp}</div>', unsafe_allow_html=True)

        st.divider()

        # Section 4: Key Projects (Together)
        st.markdown("### 🚀 Key Projects")
        projects = info.get('projects', [])
        
        if not projects or all(isinstance(p, dict) and p.get('project_name') == 'Not Found' for p in projects):
            st.info("No projects found in resume.")
        else:
            # Get valid projects
            project_list = [p for p in projects if isinstance(p, dict) and p.get('project_name') != 'Not Found']
            
            if project_list:
                # Display projects one below the other
                for proj in project_list:
                    desc_html = ""
                    if proj.get('description'):
                        bullets = "".join([f"• {d}<br>" for d in proj['description']])
                        desc_html = f'<div style="color:#94a3b8; font-size:0.9rem; margin-top:8px;">{bullets}</div>'
                    
                    tech_html = ""
                    if proj.get('technologies'):
                        tech_pills = "".join([f'<span class="skill-pill" style="font-size:0.7rem; padding:3px 8px;">{t}</span>' for t in proj['technologies']])
                        tech_html = f'<div style="margin-top:10px;">{tech_pills}</div>'

                    st.markdown(f"""
<div class="glass-card" style="padding:20px; margin-bottom:15px; border-left:4px solid #a855f7;">
<div style="color:white; font-weight:700; font-size:1.1rem;">{proj['project_name']}</div>
{desc_html}
{tech_html}
</div>""", unsafe_allow_html=True)
            
            # Display string-based projects
            string_projects = [p for p in projects if isinstance(p, str) and p != 'Not Found']
            if string_projects:
                st.markdown("**Other Projects:**")
                for proj in string_projects:
                    st.markdown(f'<div class="glass-card" style="padding:15px; margin-bottom:10px; border-left:4px solid #a855f7; color:#94a3b8;">{proj}</div>', unsafe_allow_html=True)

# ========== TAB 3: CAREER ALIGNMENT ==========
with tab3:
    if not st.session_state.extracted_info:
        st.warning("Please upload and process your resume first.")
    else:
        st.markdown("### 🎯 Ideal Role Alignment")
        st.write("Analyzing current market opportunities against your profile...")
        
        if st.button("🔍 Generate AI Recommendations", type="primary"):
            with st.spinner("Executing Vector Similarity Search..."):
                engine = JobRecommendationEngine()
                if os.path.exists(JOBS_CSV_PATH):
                    engine.load_jobs_dataset(JOBS_CSV_PATH)
                else:
                    engine.create_dummy_jobs_data(num_jobs=30)
                
                # ✅ FIT VECTORIZER FIRST!
                resume_text = st.session_state.parsed_result.get('cleaned_text', "")
                if not resume_text:
                    st.error("No text available for recommendation. Please re-upload your resume.")
                    st.stop()
                all_texts = [resume_text] + engine.jobs_df['job_description'].tolist()
                engine.fit_tfidf_vectorizer(all_texts, max_features=1000)
                
                # NOW get recommendations with fitted vectorizer
                recs = engine.get_recommendations(
                    resume_text, 
                    extracted_info=st.session_state.get('extracted_data'),
                    top_n=TOP_N_RECOMMENDATIONS, 
                    threshold=SIMILARITY_THRESHOLD
                )
                st.session_state.recommendations = recs

        if st.session_state.recommendations is not None:
            recs = st.session_state.recommendations
            if recs.empty:
                st.error("No jobs found above the selected threshold. Try lowering the 'Accuracy Level' in the sidebar.")
            else:
                for idx, row in recs.iterrows():
                    score = int(row['similarity_score'] * 100)
                    
                    # Extract job links properly
                    view_link = row.get("job_url") or row.get("link") or "https://indeed.com"
                    apply_link = row.get("apply_url") or row.get("job_url") or row.get("link") or "https://indeed.com"
                    company_link = row.get("company_url") or row.get("job_url") or row.get("link") or "https://indeed.com"
                    
                    # Clean and format job description
                    description = str(row.get("job_description", "")).strip()
                    
                    # Remove repeated spaces/newlines
                    description = re.sub(r'\s+', ' ', description)
                    
                    # Split into readable sections
                    description = description.replace("Responsibilities", "\n\n### Responsibilities\n")
                    description = description.replace("Requirements", "\n\n### Requirements\n")
                    description = description.replace("What will you be doing?", "\n\n### Key Responsibilities\n")
                    description = description.replace("What about you?", "\n\n### Qualifications\n")
                    description = description.replace("Benefits", "\n\n### Benefits\n")
                    description = description.replace("Mandatory belongings", "\n\n### Mandatory Requirements\n")
                    description = description.replace("Skills Requirements", "\n\n### Skills Requirements\n")
                    
                    # Extract and format skills
                    required_skills = row.get('required_skills', 'Not specified')
                    if isinstance(required_skills, str) and required_skills.strip():
                        skills_list = [s.strip() for s in required_skills.split(',')]
                        skills_html = "".join([f'<span class="skill-pill" style="font-size:0.75rem; padding:4px 10px;">{skill}</span>' for skill in skills_list if skill])
                    else:
                        skills_html = '<span style="color:#94a3b8; font-style:italic;">No specific skills listed</span>'
                    
                    # ─────────────────────────────────────────────────────────────
                    # CARD HEADER
                    # ─────────────────────────────────────────────────────────────
                    st.markdown(f"""
                    <div class="glass-card" style="padding:0; overflow:hidden; margin-bottom:10px;">
                        <div style="display:flex; justify-content:space-between; align-items:flex-start; padding:25px 30px; background:linear-gradient(135deg, rgba(99,102,241,0.08), rgba(168,85,247,0.08)); border-bottom:1px solid rgba(255,255,255,0.05);">
                            <div style="flex:1; padding-right:30px;">
                                <h3 style="margin:0 0 8px 0; color:white; font-size:1.3rem; font-weight:800;">
                                    {row['job_title']}
                                </h3>
                                <p style="color:#818cf8; font-weight:700; margin:0; font-size:0.95rem;">
                                    🏢 {row['company']}
                                </p>
                            </div>
                            <div style="text-align:center; flex-shrink:0;">
                                <div class="match-ring" style="--percentage:{score}%" data-score="{score}%"></div>
                                <p style="font-size:0.65rem; color:#94a3b8; margin-top:8px; font-weight:700;">
                                    MATCH
                                </p>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # ─────────────────────────────────────────────────────────────
                    # DESCRIPTION (Expandable with Preview)
                    # ─────────────────────────────────────────────────────────────
                    preview = description[:500] + "..." if len(description) > 500 else description
                    
                    with st.expander("📝 Job Description"):
                        st.markdown(preview)
                        
                        if len(description) > 500:
                            st.markdown("---")
                            st.markdown(description)
                    
                    # ─────────────────────────────────────────────────────────────
                    # REQUIRED SKILLS
                    # ─────────────────────────────────────────────────────────────
                    st.markdown(f"""
                    <div class="glass-card" style="padding:18px 30px; background:rgba(99,102,241,0.04); margin-top:-10px;">
                        <h4 style="color:#a5b4fc; font-size:0.85rem; font-weight:700; margin:0 0 12px 0; letter-spacing:0.5px; text-transform:uppercase;">
                            🛠 Required Skills
                        </h4>
                        <div style="display:flex; flex-wrap:wrap; gap:8px;">
                            {skills_html}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # ─────────────────────────────────────────────────────────────
                    # ACTION BUTTON
                    # ─────────────────────────────────────────────────────────────
                    st.link_button("✉️ Apply Now", apply_link, use_container_width=True)
                    
                    st.markdown("")  # Spacing between cards

# ─────────────────────────────────────────────────────────────────────────────
# 8. FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.divider()
st.markdown("""
<div style="text-align:center; color:#475569; padding:20px; font-size:0.9rem;">
    Powered by <b>TalentMatch Intelligence Engine</b> • Built for modern recruitment 💎
</div>
""", unsafe_allow_html=True)