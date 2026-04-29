import pdfplumber
import docx
import os
import re


def extract_text_from_pdf(pdf_path):
    try:
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            print(f"📄 PDF has {len(pdf.pages)} pages")

            for page_num, page in enumerate(pdf.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
                else:
                    print(f"⚠️ Page {page_num} returned empty text")

        if not text.strip():
            raise ValueError("No text could be extracted")

        return text

    except FileNotFoundError:
        print(f"❌ File not found: {pdf_path}")
        return None
    except Exception as e:
        print(f"❌ Extraction error: {str(e)}")
        return None


def extract_text_from_docx(docx_path):
    try:
        text = ""
        doc = docx.Document(docx_path)
        for para in doc.paragraphs:
            if para.text.strip():
                text += para.text + "\n"
        
        if not text.strip():
            raise ValueError("No text could be extracted")
            
        return text
    except FileNotFoundError:
        print(f"❌ File not found: {docx_path}")
        return None
    except Exception as e:
        print(f"❌ DOCX Extraction error: {str(e)}")
        return None


def clean_text(text):
    if not text:
        return ""

    # 1. Fix PDF encoding artifacts (cid:123)
    text = re.sub(r'\(cid:\d+\)', ' ', text)
    text = re.sub(r'cid:\d+', ' ', text)

    # 2. Split CamelCase (e.g. SoftwareEngineer -> Software Engineer)
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)

    # 3. Clean horizontal whitespace but PRESERVE newlines
    lines = []
    for line in text.split('\n'):
        # Normalize internal spaces
        clean_line = re.sub(r'[ \t]+', ' ', line).strip()
        # Filter out tiny artifacts
        if len(clean_line) > 1:
            lines.append(clean_line)
    
    # Normalize multiple newlines to double newlines
    text = '\n'.join(lines)
    text = re.sub(r'\n\s*\n', '\n\n', text)

    return text.strip()


def parse_resume(file_path):
    print(f"\n🔍 Parsing: {file_path}")

    if file_path.lower().endswith('.pdf'):
        raw_text = extract_text_from_pdf(file_path)
    elif file_path.lower().endswith('.docx'):
        raw_text = extract_text_from_docx(file_path)
    else:
        print(f"❌ Unsupported file format: {file_path}")
        return None

    if raw_text is None:
        return None

    cleaned_text = clean_text(raw_text)

    print(f"✅ Extracted: {len(raw_text)} chars")
    print(f"✅ Cleaned: {len(cleaned_text)} chars")

    return {
        "file_path": file_path,
        "raw_text": raw_text,
        "cleaned_text": cleaned_text,
        "text_length": len(cleaned_text)
    }


if __name__ == "__main__":
    print("=" * 50)
    print("RESUME PARSER - TEAM 1")
    print("=" * 50)

    sample_file = "data/sample_resumes/sample.pdf"

    if os.path.exists(sample_file):
        result = parse_resume(sample_file)
        if result:
            print("\n📋 Preview:")
            print("-" * 50)
            print(result['cleaned_text'][:500])
    else:
        print(f"⚠️ Sample not found: {sample_file}")

