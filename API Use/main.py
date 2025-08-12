import pandas as pd
from extract import extract_company_info
import time

def read_paragraphs(filename="essay.txt"):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    # Split by double newlines (paragraphs)
    paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]
    return paragraphs

def main():
    paragraphs = read_paragraphs()
    results = []
    
    for i, para in enumerate(paragraphs, start=1):
        print(f"Processing paragraph {i}...")
        data = extract_company_info(para)
        if data:
            results.append(data)
        else:
            print(f"Failed to extract data from paragraph {i}")
        time.sleep(1.5)  # To avoid quota/rate limit errors
    
    # Post-process founders list to string (comma separated)
    for r in results:
        r['founders'] = ", ".join(r.get('founders', []))
    
    # Create dataframe with proper column order and names as expected
    df = pd.DataFrame(results)
    df = df.rename(columns={
        "company_name": "Company Name",
        "founding_date": "Founded in",
        "founders": "Founded by"
    })
    
    df.index += 1  # Start S.N. from 1
    df.index.name = "S.N."
    
    df.to_csv("company_info.csv")
    print("Saved company_info.csv successfully.")

if __name__ == "__main__":
    main()
