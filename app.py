import re
import streamlit as st
import pandas as pd
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

JOBS={
"Data Analyst":(["python","sql","excel","power bi","statistics","pandas"],"Analyse business data, create dashboards, write SQL queries and communicate insights."),
"Data Scientist":(["python","machine learning","statistics","pandas","numpy","scikit-learn"],"Build machine learning models, analyse datasets and perform statistical analysis."),
"Web Developer":(["html","css","javascript","react","git","api"],"Build responsive websites using HTML CSS JavaScript and APIs."),
"Python Developer":(["python","oop","django","flask","sql","debugging"],"Develop Python applications, use databases and APIs, and debug software."),
"Digital Marketing":(["seo","social media","content marketing","google analytics","canva","communication"],"Plan digital campaigns, manage social media and analyse marketing performance."),
"Business Analyst":(["excel","sql","power bi","requirements analysis","communication","documentation"],"Gather business requirements, analyse processes and prepare reports.")
}
SKILLS=sorted({s for v in JOBS.values() for s in v[0]})
st.set_page_config(page_title="AI Resume Screening",page_icon="📄",layout="wide")
st.title("AI-Based Resume Screening & Job Recommendation System")
st.caption("Educational prototype only — not an employment decision tool.")
with st.sidebar:
    name=st.text_input("Candidate name","Student Candidate")
    file=st.file_uploader("Upload resume PDF",type=["pdf"])
    pasted=st.text_area("Or paste resume text",height=180)
resume=pasted or ""
if file:
    try: resume="\n".join(p.extract_text() or "" for p in PdfReader(file).pages)
    except Exception as e: st.error(str(e))
role=st.selectbox("Choose job role",list(JOBS))
required,desc=JOBS[role]
desc=st.text_area("Job description",desc)
required_text=st.text_input("Required skills",", ".join(required))
required=[x.strip().lower() for x in required_text.split(",") if x.strip()]
def score(text,job,req):
    mat=TfidfVectorizer(stop_words="english",ngram_range=(1,2)).fit_transform([text,job])
    sim=cosine_similarity(mat[0:1],mat[1:2])[0][0]*100
    low=text.lower()
    found={s for s in SKILLS if re.search(r"(?<![a-z0-9])"+re.escape(s)+r"(?![a-z0-9])",low)}
    matched=sorted(found&set(req)); missing=sorted(set(req)-found)
    cov=100*len(matched)/len(req) if req else 0
    return round(.55*sim+.45*cov,1),round(sim,1),round(cov,1),matched,missing
if st.button("Screen Resume & Recommend",type="primary",use_container_width=True):
    if len(resume.strip())<30: st.warning("Upload a readable PDF or paste resume text (at least 30 characters).")
    else:
        total,sim,cov,matched,missing=score(resume,desc,required)
        st.success(f"Screening completed for {name}")
        a,b,c=st.columns(3); a.metric("Overall match score",f"{total}%"); b.metric("Text similarity",f"{sim}%"); c.metric("Skill coverage",f"{cov}%")
        x,y=st.columns(2); x.subheader("Matched skills"); x.write(", ".join(matched) or "None detected")
        y.subheader("Skills to improve"); y.write(", ".join(missing) or "All listed skills detected")
        rec=[]
        for r,(skills,jd) in JOBS.items():
            s,_,_,m,_=score(resume,jd,skills); rec.append({"Job role":r,"Match score":s,"Matched skills":", ".join(m)})
        st.subheader("Job recommendations")
        st.dataframe(pd.DataFrame(rec).sort_values("Match score",ascending=False),use_container_width=True,hide_index=True)
        st.caption("Scores are heuristic text/skill indicators, not hiring probabilities or guarantees. Use human review and fair assessment.")
