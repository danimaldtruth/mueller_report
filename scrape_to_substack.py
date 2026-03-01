import pdfplumber
import requests
import os

# Using the Just Security searchable version (Volume II - Obstruction)
url = "https://www.justsecurity.org/wp-content/uploads/2019/04/Muelller-Report-Redacted-Vol-II-Released-04.18.2019-Word-Searchable.-Reduced-Size.pdf"
pdf_path = "mueller_report_vol2.pdf"

def run_scraper():
    if not os.path.exists(pdf_path):
        print("Downloading Searchable Volume II...")
        r = requests.get(url)
        with open(pdf_path, 'wb') as f: f.write(r.content)

    evidence_points = []
    
    with pdfplumber.open(pdf_path) as pdf:
        print(f"Scanning {len(pdf.pages)} pages for evidence...")
        # Volume II is where the 10 obstruction incidents are
        for page in pdf.pages:
            text = page.extract_text()
            if not text: continue
            
            # The "Three Elements" are the smoking guns in this report
            keywords = ["Substantial evidence", "Corrupt intent", "Obstructive act"]
            
            for key in keywords:
                if key in text:
                    # Clean up the text for Markdown
                    clean_text = text.replace('\n', ' ').strip()
                    evidence_points.append(f"### Evidence: {key}\n**Page {page.page_number}**\n\n> {clean_text[:600]}...\n\n---\n")

    with open("substack_draft.md", "w") as f:
        f.write("# Scraped Evidence: Mueller Report Vol II\n\n")
        if evidence_points:
            f.write("\n".join(evidence_points))
            print(f"Success! Found {len(evidence_points)} points of evidence.")
        else:
            f.write("No evidence found. Check if keywords match exactly.")
            print("Search complete, but no keywords found.")

run_scraper()
