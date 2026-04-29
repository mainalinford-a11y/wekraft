import pypdf
import json
import os
import re

def extract_pdf_data(pdf_path):
    print(f"Reading {pdf_path}...")
    try:
        reader = pypdf.PdfReader(pdf_path)
        full_text = ""
        for page in reader.pages:
            full_text += page.extract_text() + "\n"
        
        # User requested specific casing: Wekraft (not WeKraft)
        # We will normalize this in the extracted text
        full_text = full_text.replace("WeKraft", "Wekraft")
        
        return full_text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None

def main():
    pdf_path = r"C:\Users\BATACH DIGITAL\Downloads\SkillSeed applications guide (5).pdf"
    output_json = "src/data/websiteKnowledge.json"
    
    # 1. Extract Text
    text = extract_pdf_data(pdf_path)
    if not text:
        return

    print("Extracting intelligence from text...")
    
    # Simple logic to find Q&A or sections
    # Often guides have headers or bullet points. We will grab paragraphs.
    
    # 2. Extract FAQs (looking for Question marks)
    faqs = []
    # Simple regex to find sentences ending with ?
    questions = re.findall(r'([^.!?\n]+\?)', text)
    for q in questions:
        q = q.strip()
        if len(q) > 10: # avoid noise
            # Find the paragraph after the question
            start_idx = text.find(q) + len(q)
            # Find next paragraph (approx)
            end_idx = text.find("\n\n", start_idx)
            if end_idx == -1: end_idx = len(text)
            answer = text[start_idx:end_idx].strip()
            if len(answer) > 20:
                faqs.append({
                    "question": q,
                    "answer": answer
                })

    # 3. Load existing knowledge and merge
    if os.path.exists(output_json):
        with open(output_json, 'r') as f:
            knowledge = json.load(f)
    else:
        knowledge = {"faqs": []}

    # Clean existing data based on user instruction (WeKraft -> Wekraft)
    knowledge_str = json.dumps(knowledge)
    knowledge_str = knowledge_str.replace("WeKraft", "Wekraft")
    knowledge = json.loads(knowledge_str)
    
    # Append unique FAQs
    existing_questions = [f["question"].lower() for f in knowledge["faqs"]]
    for f in faqs:
        if f["question"].lower() not in existing_questions:
            knowledge["faqs"].append(f)
            existing_questions.append(f["question"].lower())

    # Add whole text as raw knowledge for searching if needed
    knowledge["raw_source_text"] = text

    # 4. Save
    with open(output_json, 'w') as f:
        json.dump(knowledge, f, indent=2)
    
    print(f"Successfully updated {output_json} with {len(faqs)} new points of interest.")

if __name__ == "__main__":
    main()
