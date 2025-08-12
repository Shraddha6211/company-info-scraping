import google.generativeai as genai
import os
from dotenv import load_dotenv
import json
import re
from datetime import datetime

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

model_name = "models/gemini-1.5-pro-latest"
model = genai.GenerativeModel(model_name)

def clean_date(date_str):
    """
    Normalize the founding date to YYYY-MM-DD.
    If only year -> YYYY-01-01
    If year and month -> YYYY-MM-01
    """
    # parsing full date
    for fmt in ("%Y-%m-%d", "%B %d, %Y", "%b %d, %Y", "%Y-%m", "%Y"):
        try:
            dt = datetime.strptime(date_str, fmt)
            
            if fmt == "%Y":
                return dt.strftime("%Y-01-01")
            elif fmt == "%Y-%m":
                return dt.strftime("%Y-%m-01")
            else:
                return dt.strftime("%Y-%m-%d")
        except ValueError:
            continue
    # fallback: extract year only with regex
    year_match = re.search(r"\b(19|20)\d{2}\b", date_str)
    if year_match:
        return f"{year_match.group(0)}-01-01"
    return "Unknown"

def extract_company_info(paragraph):
    """
    Send paragraph to Gemini API and parse the JSON output.
    Return a dict with keys: company_name, founding_date, founders (list)
    """
    prompt = f"""
Extract the company name, founding date (YYYY-MM-DD), and founders (Python list) from this text:

{paragraph}

Return only valid JSON with keys: company_name, founding_date, founders.
"""
    try:
        response = model.generate_content(prompt)
        # Parse JSON safely
        data = json.loads(response.text)
        
        # Clean/normalize date
        data['founding_date'] = clean_date(data.get('founding_date', 'Unknown'))
        
        # Ensure founders is a list of strings
        founders = data.get('founders', [])
        if isinstance(founders, str):
            # If string, try to eval list or convert
            try:
                founders = json.loads(founders.replace("'", '"'))
            except Exception:
                founders = [founders]
        data['founders'] = founders
        
        return data
    except Exception as e:
        print(f"Error extracting from paragraph: {e}")
        return None
