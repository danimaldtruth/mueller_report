import pdfplumber
import pandas as pd

def extract_obstruction_summary(pdf_path):
    findings = []
    
    with pdfplumber.open(pdf_path) as pdf:
        # Volume II Executive Summary typically starts around page 213 
        # (varies by version, but let's scan for the header)
        for page in pdf.pages:
            text = page.extract_text()
            if text and "EXECUTIVE SUMMARY TO VOLUME II" in text:
                print(f"Found Summary at Page {page.page_number}")
                
                # List of specific incidents to look for
                incidents = [
                    "Conduct involving FBI Director Comey",
                    "The President's efforts to remove the Special Counsel",
                    "Efforts to prevent disclosure of Trump Tower emails",
                    "Conduct toward Flynn, Manafort",
                    "Conduct toward Michael Cohen"
                ]
                
                for incident in incidents:
                    if incident.lower() in text.lower():
                        # Extract the paragraph for your Substack
                        findings.append({
                            "Incident": incident,
                            "Page": page.page_number,
                            "Snippet": text.split(incident)[1][:300] + "..."
                        })
    
    return pd.DataFrame(findings)

# Run and save to CSV for your Substack drafting
df = extract_obstruction_summary("mueller_report.pdf")
df.to_csv("substack_notes.csv", index=False)
print("Scraping complete. Check substack_notes.csv")
