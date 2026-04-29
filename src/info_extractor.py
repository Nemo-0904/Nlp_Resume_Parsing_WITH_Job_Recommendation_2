import re
import json
from pathlib import Path

# Optional NLP
try:
    import spacy
    try:
        nlp = spacy.load("en_core_web_sm")
    except:
        nlp = None
except:
    nlp = None


# =============================================================================
# CONFIG
# =============================================================================

SECTION_PATTERNS = {
    "education": r"education|academic|qualification|academic background",
    "experience": r"experience|work\s*experience|employment|internship",
    "projects": r"projects?|personal\s*projects?",
    "skills": r"skills?|technical\s*skills?",
    "summary": r"summary|objective|profile",
}

_ALL_SECTION_RE = re.compile(
    r'^\s*[\d\.\-\*•]*\s*(' + '|'.join(SECTION_PATTERNS.values()) + r')\s*[:\-]?\s*$',
    re.I
)

SKILL_SYNONYMS = {
    "ml": "machine learning",
    "dl": "deep learning",
    "js": "javascript",
    "reactjs": "react",
    "nodejs": "node"
}


# =============================================================================
# CLEANING
# =============================================================================

def clean_text(text):
    text = re.sub(r'\(cid:\d+\)', ' ', text)
    text = re.sub(r'cid:\d+', ' ', text)
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)

    lines = text.split('\n')
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in lines]
    lines = [l for l in lines if len(l) > 1]

    return '\n'.join(lines)


# =============================================================================
# HELPERS
# =============================================================================

def load_skill_keywords(path="utils/skill_keywords.txt"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return set(line.strip().lower() for line in f if line.strip())
    except:
        print("⚠️ Skills file not found")
        return set()


def _extract_section_lines(lines, pattern):
    header_re = re.compile(r'^\s*[\d\.\-\*•]*\s*(' + pattern + r')\s*[:\-]?\s*$', re.I)
    inside = False
    section = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if header_re.match(line):
            inside = True
            continue

        if inside:
            if _ALL_SECTION_RE.match(line):
                break
            section.append(line)

    return section


# =============================================================================
# NAME
# =============================================================================

def extract_name(text, lines):
    # More permissive name regex for the start of a line
    name_re = re.compile(r"^[A-Za-z][a-zA-Z'.\-\s]{2,40}")

    for line in lines[:10]:
        # Remove phone numbers from the line for name checking
        line_no_phone = re.sub(r'\+?\d[\d\-\s\(\)]{8,}', '', line).strip()
        # Remove emails
        line_clean = re.sub(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', '', line_no_phone).strip()
        # Remove common separators
        line_clean = re.split(r'[|#•\t]|\s{2,}', line_clean)[0].strip()
        
        if not line_clean or len(line_clean) < 3:
            continue

        # Skip if it's a known section header
        if any(re.match(r'^\s*'+p+r'\s*$', line_clean, re.I) for p in SECTION_PATTERNS.values()):
            continue
        
        # Skip if it looks like a job title or common resume header
        if any(x in line_clean.lower() for x in ["engineer", "developer", "manager", "intern", "analyst", "curriculum", "resume", "vitae", "skills", "experience", "education", "projects"]):
            continue

        if name_re.match(line_clean):
            words = line_clean.split()
            if 1 <= len(words) <= 4:
                return line_clean.title()

    if nlp:
        doc = nlp(text[:400])
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                return ent.text.title()

    # Final fallback: return the first line's first part if it's short
    if lines:
        first_part = re.split(r'[|#•\t]|\s{2,}', lines[0])[0].strip()
        if 2 < len(first_part) < 30 and not any(x in first_part.lower() for x in ["@", "resume", "cv"]):
            return first_part.title()

    return "Candidate"


# =============================================================================
# CONTACT
# =============================================================================

def extract_email(text):
    match = re.search(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', text)
    return match.group() if match else "Not Found"


def extract_phone(text):
    match = re.search(
        r'(\+?\d{1,3}[\s\-]?\(?\d{3,5}\)?[\s\-]?\d{3,5}[\s\-]?\d{4,5})|(\b[6-9]\d{9}\b)',
        text
    )
    return match.group() if match else "Not Found"


# =============================================================================
# SKILLS
# =============================================================================

def extract_skills(text, skill_keywords):
    text = text.lower()

    for short, full in SKILL_SYNONYMS.items():
        text = text.replace(short, full)

    found = set()

    for skill in skill_keywords:
        pattern = r'(?:^|(?<!\w))' + re.escape(skill) + r'(?!\w)'
        if re.search(pattern, text):
            found.add(skill)

    return sorted(found)


# =============================================================================
# EXPERIENCE PARSER (IMPROVED)
# =============================================================================

def parse_experience_items(lines):
    items = []
    current = None

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Check if it's a bullet using regex for common symbols
        is_bullet = bool(re.match(r'^\s*[•\-\*➢▪–—]', line))
        
        # Check if it's a date-carrying line (header signal)
        has_date = re.search(r'\b(19|20)\d{2}\b|Present|Current', line, re.I)
        # Check if it's a known company/role signal
        is_org = re.search(r'\b(Pvt|Ltd|Inc|Corp|University|Institute|Company|Labs|Firm|Agency)\b', line, re.I)

        if is_bullet:
            if current:
                # Remove the bullet character and leading space
                desc = re.sub(r'^\s*[•\-\*➢▪–—]\s*', '', line)
                current["description"].append(desc)
            continue

        # If it's NOT a bullet
        # Should we start a NEW item or append to the current header?
        if has_date or is_org or current is None:
            # If it's a new header line
            if current and (has_date or is_org):
                # Only start new if the current one already has a title/description
                # or if this line is clearly a new company
                items.append(current)
                current = {"role": line, "company": "", "duration": "", "description": []}
            elif current:
                # Append to current header (e.g. Role was line 1, Company is line 2)
                current["role"] += " " + line
            else:
                current = {"role": line, "company": "", "duration": "", "description": []}
        else:
            # Not a bullet, no date, no org... 
            # Check if it's a continuation of a bullet or a sub-header
            if current and current["description"]:
                # If the previous line was a bullet, this might be a continuation
                # Especially if it starts with lowercase or common non-start words
                if line[0].islower() or line.startswith(('and', 'with', 'using', 'in', 'on')):
                    current["description"][-1] += " " + line
                else:
                    current["description"].append(line)
            elif current:
                # Still in the header part
                current["role"] += " " + line

    if current:
        items.append(current)

    # Post-process items to separate role/company/duration from the accumulated header string
    for item in items:
        header = item["role"]
        # Try to extract date
        date_match = re.search(r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[\s\d,]*\d{4}.*?(?:Present|Current|\d{4})|(?:\d{2}/)?\d{4}.*?(?:Present|Current|\d{4})', header, re.I)
        if date_match:
            item["duration"] = date_match.group().strip()
            header = header.replace(item["duration"], "")
        
        # Try to extract company (look for separators or "at")
        parts = re.split(r'[|@]|(?:\s+at\s+)', header, flags=re.I)
        if len(parts) >= 2:
            item["role"] = parts[0].strip()
            item["company"] = parts[1].strip()
        else:
            # If no clear separator, check if first line was company (has Pvt/Ltd)
            # and second was role, or vice versa.
            # For now, just keep it as role if no separator found
            item["role"] = header.strip()
            
    return items if items else [{"role": "Not Found", "description": []}]


# =============================================================================
# PROJECT PARSER (IMPROVED)
# =============================================================================

def parse_project_items(lines):
    items = []
    current = None

    for line in lines:
        line = line.strip()
        if not line:
            continue

        is_bullet = line.startswith(("*", "-", "•"))

        if not is_bullet:
            if current:
                items.append(current)

            current = {
                "project_name": line,
                "technologies": [],
                "description": []
            }

        else:
            if current:
                desc = re.sub(r'^[*\-•]\s*', '', line)
                current["description"].append(desc)

                techs = re.findall(
                    r'\b(python|sql|machine learning|react|node|tensorflow|pandas|numpy)\b',
                    desc.lower()
                )
                current["technologies"].extend(techs)

    if current:
        items.append(current)

    for item in items:
        item["technologies"] = list(set(item["technologies"]))

    return items if items else [{"project_name": "Not Found"}]


# =============================================================================
# EDUCATION (SIMPLE)
# =============================================================================

def parse_education(lines):
    return [{"degree_info": line} for line in lines] if lines else []


# =============================================================================
# MAIN FUNCTION
# =============================================================================

def extract_information(text, skill_keywords=None):
    if not text:
        return None

    text = clean_text(text)
    lines = text.split("\n")

    if skill_keywords is None:
        skill_keywords = load_skill_keywords()

    exp = _extract_section_lines(lines, SECTION_PATTERNS["experience"])
    edu = _extract_section_lines(lines, SECTION_PATTERNS["education"])
    proj = _extract_section_lines(lines, SECTION_PATTERNS["projects"])

    return {
        "name": extract_name(text, lines),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text, skill_keywords),
        "education": parse_education(edu),
        "experience": parse_experience_items(exp),
        "projects": parse_project_items(proj),
    }


# =============================================================================
# SAVE OUTPUT
# =============================================================================

def save_output(data, path="output.json"):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


# =============================================================================
# TEST
# =============================================================================

if __name__ == "__main__":
    sample = """
    Asawari Rawatale   +91-8482843864
    Roll No.: 221061054 # avrawatale 22@el.vjti.ac.in
    B.Tech in Electronics Engineering # asawari.rawatale03@gmail.com
    
    SKILLS
    Python, Machine Learning, SQL

    EXPERIENCE
    Faclon Labs Pvt. Ltd. May 2025 – July 2025
    Embedded Hardware Engineer Mumbai
    – Automated the ITC Mysore plant using 2M-PLC door sensors and WiFi gateways,
    real-time IOSENSE monitoring.
    – Integrated MQTT, Modbus RS485, LoRa, WiFi, and 4G gateways; built
    backend logic in Node-RED.
    
    EDUCATION
    B.Tech Computer Science
    XYZ University
    """

    result = extract_information(sample)
    print(json.dumps(result, indent=2))