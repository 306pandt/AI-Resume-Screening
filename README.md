# AI-Based Resume Screening and Job Recommendation System

## Run
1. Extract this ZIP.
2. Open a terminal in the project folder.
3. Run:
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Files
- app.py: Streamlit app
- resume_job_demo_dataset.csv: 480 synthetic practice rows across six job roles
- Project_Report.md: report content
- requirements.txt: dependencies

## Colab
Upload the CSV to Google Colab to inspect it and practise TF-IDF. For the interactive Streamlit app, run the commands above on a computer after extracting the ZIP.

## Limitations
This educational prototype uses TF-IDF text similarity and predefined skill keywords. Scores are not hiring probabilities, suitability verdicts or guarantees. The synthetic dataset is not real candidate data and is not used to train a hiring classifier. Do not use this tool to automatically reject or select real applicants. Human review, consent, privacy and fairness safeguards are essential. Scanned image-only PDFs are not OCR-processed.
