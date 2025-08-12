import re
import spacy
import pandas as pd
from dateutil.parser import parse
from collections import defaultdict

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

def normalize_date(date_str):
    try:
        dt = parse(date_str, fuzzy=True)
        return dt.strftime("%Y-%m-%d")
    except:
        # fallback: try to extract year only
        year_match = re.search(r"\b(19|20)\d{2}\b", date_str)
        if year_match:
            return f"{year_match.group(0)}-01-01"
        return "Unknown"

def extract_info_from_sentence(sent):
    doc = nlp(sent)
    orgs = [ent.text for ent in doc.ents if ent.label_ == "ORG"]
    dates = [ent.text for ent in doc.ents if ent.label_ == "DATE"]
    persons = [ent.text for ent in doc.ents if ent.label_ == "PERSON"]
    return orgs, dates, persons

def clean_founders(founders_list):
    # split by ',' and 'and'
    combined = ", ".join(founders_list)
    combined = combined.replace(" and ", ", ")
    founders = [f.strip() for f in combined.split(",") if f.strip()]
    if not founders:
        return ["Unknown"]
    return founders

def main():
    with open("essay.txt", "r", encoding="utf-8") as f:
        text = f.read()

    # Split into paragraphs, then sentences
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

    # Data store: company -> info dict with keys 'dates', 'founders'
    company_data = defaultdict(lambda: {"dates": [], "founders": []})

    for para in paragraphs:
        # Split paragraph into sentences using spaCy
        doc = nlp(para)
        sentences = [sent.text.strip() for sent in doc.sents]

        for sent in sentences:
            # Process only sentences likely to have founding info
            if re.search(r"\bfound(ed|ing)?\b", sent, re.I) or re.search(r"\b(established|started|launched)\b", sent, re.I):
                orgs, dates, persons = extract_info_from_sentence(sent)

                # Heuristics:
                # If no org found, try to extract company name from regex before "founded" etc.
                if not orgs:
                    m = re.search(r"([A-Z][\w&.,\s]+?) (?:was )?(founded|established|started|launched)", sent, re.I)
                    if m:
                        orgs = [m.group(1).strip(",.")]

                # Add data to company_data
                for org in orgs:
                    if dates:
                        for d in dates:
                            company_data[org]["dates"].append(normalize_date(d))
                    if persons:
                        company_data[org]["founders"].extend(persons)
                    else:
                        # Try extracting founders with regex fallback
                        f_match = re.search(r"by ([^.]+)", sent, re.I)
                        if f_match:
                            founders_raw = f_match.group(1)
                            # Split and clean
                            founders = re.split(r",| and ", founders_raw)
                            company_data[org]["founders"].extend([f.strip() for f in founders if f.strip()])

    # Prepare final data list
    output = []
    sn = 1
    for company, info in company_data.items():
        # Pick earliest date or Unknown
        dates = [d for d in info["dates"] if d != "Unknown"]
        founding_date = min(dates) if dates else "Unknown"

        founders = clean_founders(info["founders"])

        output.append({
            "S.N.": sn,
            "Company Name": company,
            "Founded in": founding_date,
            "Founded by": ", ".join(founders)
        })
        sn += 1

    # Save to CSV
    df = pd.DataFrame(output)
    df.to_csv("companyinfo.csv", index=False)
    print("Extraction complete. Data saved to companyinfo.csv")

if __name__ == "__main__":
    main()
