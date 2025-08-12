README – Company Information Extraction
📌 Project Overview
This project extracts company-related information (Company Name, Founded Year, and Founder(s)) from a large essay-like text and exports it into a CSV file named companyinfo.csv.
The task was originally intended to use the LangChain Expression Language (LCEL), but I also explored pure Python with regex to complete it.

🛠 Tools & Technologies Used
Python (primary language)

LangChain Expression Language (LCEL) – for structured extraction

Regex (Regular Expressions) – for pure Python parsing

CSV module – to save extracted results

OpenAI API – for LCEL-based text extraction

⚠ Challenges Faced & Solutions
Quota Limits on OpenAI API

Problem: My API calls hit quota limits mid-way.

Solution: Used an alternative email account with fresh API credits to continue work.

Lesson: Always keep a backup API plan for time-sensitive projects.

Unstructured Essay Format

Problem: The input text was in paragraph/essay style, not a neat table.

Solution: Broke text into logical sections and applied regex patterns to detect:

Company Name

Founded Date

Founder(s)

Fallback to Pure Python

While LCEL is powerful, I wanted a backup in case of API failures.

Created a pure Python + regex solution that runs offline and still produces companyinfo.csv.

📂 Project Structure
graphql
Copy
Edit
company_extraction/
│── essay.txt              # Input essay with company details
│── lcel_extraction.py     # LangChain Expression Language approach
│── regex_extraction.py    # Pure Python + Regex approach
│── companyinfo.csv        # Output CSV file
│── README.md              # Documentation
🚀 Methods Used
1. LCEL Extraction
Loaded essay text from essay.txt.

Defined a structured schema for extraction.

Used LCEL with OpenAI API to parse text.

Saved extracted results into companyinfo.csv.

2. Pure Python + Regex Extraction
Used Python’s re module to match:

python
Copy
Edit
company_pattern = r"([A-Z][\w\s\.,&\-]+?(?:Inc|Ltd|Corporation|Co\., Ltd|SE))"
founded_pattern = r"(\d{4}(?:-\d{2}-\d{2})?|Unknown)"
founder_pattern = r"([A-Z][\w\s\.,\-']+)"
Iterated through matches, cleaned results, and wrote to CSV using Python’s csv module.

📊 Output Format
The generated CSV contains the following columns:

python-repl
Copy
Edit
S.N.,Company Name,Founded in,Founded by
1,The Coca-Cola Company,Unknown,Dr
2,Samsung Electronics Co., Ltd,Unknown,Lee Byung-chul in Su-dong, South Korea
...
✅ Lessons Learned
Always plan API usage to avoid last-minute quota issues.

Regex is still a strong tool for simple extraction tasks.

Having two approaches (LCEL + pure Python) increases reliability.

Structuring unstructured data is a multi-step process.
