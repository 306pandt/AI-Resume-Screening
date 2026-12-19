# Project Report: AI-Based Resume Screening and Job Recommendation System

## Abstract
This educational Natural Language Processing application compares resume text with job descriptions and recommends example job roles. It extracts selectable PDF text or accepts pasted text, detects predefined skills, calculates TF-IDF cosine similarity and skill coverage, and combines them into an indicative matching score.

## Objectives
- Read resume text from PDF or pasted text.
- Detect predefined skills.
- Compare resume text with job descriptions.
- Calculate text similarity and skill coverage.
- Recommend example job roles and show missing skills.

## Tools
Python, Streamlit, Pandas, Scikit-learn, TF-IDF, cosine similarity and pypdf.

## Methodology
Resume input → PDF text extraction → keyword skill detection → TF-IDF vectorisation → cosine similarity → skill coverage → indicative score → job-role recommendations. Overall score = 55% text similarity + 45% skill coverage.

## Modules
Resume Input; PDF Text Extraction; Skill Detection; Job Description Matching; Score and Recommendation; Streamlit Results.

## Dataset
480 synthetic practice rows across six example job roles. It is not real candidate data and is not used to train a hiring classifier.

## Limitations and Ethics
Scores are indicators, not hiring probabilities or guarantees. Keyword matching may miss synonyms and context. Scanned PDFs are not OCR-processed. Do not use for automated employment decisions. Human review, candidate consent, data minimisation, secure handling and fairness checks are necessary.

## Future Scope
Add OCR with consent, expand skill vocabulary, support more formats, provide explainable matching evidence and evaluate using authorised representative data.
