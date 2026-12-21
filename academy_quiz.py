"""Bilingual educational quiz; no certification."""
QUESTIONS = (
("30 kW, 400 V, cosφ=0.9: üç fazlı akım? / Three-phase current?", ("48.1 A","75 A","30 A"),0,"I=P/(√3 U cosφ)."),
("100 m kablo + %5 pay? / Cable with 5% allowance?",("100 m","105 m","150 m"),1,"100 × 1.05 = 105 m."),
("Önceki 20 m, toplam 50 m: dönem miktarı? / Period quantity?",("70 m","50 m","30 m"),2,"50 − 20 = 30 m."),
("120 kW, cosφ=0.8: görünür güç? / Apparent power?",("150 kVA","96 kVA","120 kVA"),0,"S=P/cosφ."),
("8 kA beklenen arıza, 6 kA kesme kapasitesi? / Adequate breaking capacity?",("Yeterli / Yes","Yetersiz / No"),1,"6 kA < 8 kA; review device selection."),
)
def grade(answers):
    if len(answers)!=len(QUESTIONS): raise ValueError("Answer every question")
    if any(type(a) is not int or not 0<=a<len(q[1]) for a,q in zip(answers,QUESTIONS)): raise ValueError("Invalid answer")
    return sum(a==q[2] for a,q in zip(answers,QUESTIONS))*100//len(QUESTIONS)

def render_quiz():
    import streamlit as st
    st.header("Volteviq Academy — Quiz / Sınav")
    answers=[]
    with st.form("academy_quiz"):
        for i,(question,options,correct,explanation) in enumerate(QUESTIONS):
            answers.append(st.radio(question,range(len(options)),format_func=lambda j,o=options:o[j],key=f"quiz_{i}"))
        submitted=st.form_submit_button("Değerlendir / Grade")
    if submitted:
        st.metric("Puan / Score",grade(answers))
        for a,q in zip(answers,QUESTIONS):
            st.write(("✓ " if a==q[2] else "✗ ")+q[0]+" — "+q[1][q[2]]+" — "+q[3])
