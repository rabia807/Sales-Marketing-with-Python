import streamlit as st

st.set_page_config(
    page_title="Rabia Bashir | Statistics & Data Analytics",
    page_icon="📊",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:linear-gradient(180deg,#f7f8fc 0%,#fff 56%,#f7f9ff 100%);}
.block-container {max-width:1120px;padding-top:2rem;padding-bottom:3rem;}
.hero {padding:3rem 2.5rem;border-radius:26px;background:linear-gradient(120deg,#17213d,#38336f 60%,#6257dc);color:white;}
.hero h1 {font-family:Manrope,sans-serif;color:white;font-size:clamp(2.3rem,5vw,4rem);line-height:1.08;}
.hero p {color:#e6e7ff;font-size:1.05rem;max-width:760px;}
.kicker {color:#c9c8ff;text-transform:uppercase;letter-spacing:.15em;font-size:.75rem;font-weight:700;}
.card {background:white;border:1px solid #e8e9f3;border-radius:18px;padding:1.25rem;height:100%;box-shadow:0 8px 28px #20264a08;}
.card h3 {font-family:Manrope,sans-serif;font-size:1.05rem;}
.muted {color:#64748b;line-height:1.65;}
.tag {display:inline-block;background:#f0efff;color:#5143c5;padding:.35rem .65rem;border-radius:8px;margin:.18rem;font-size:.82rem;}
.project {background:white;border:1px solid #e5e7ef;border-radius:18px;padding:1.4rem;height:100%;}
div.stButton>button {border-radius:999px;background:#6257dc;color:white;border:0;font-weight:700;}
</style>
""", unsafe_allow_html=True)

GITHUB = "https://github.com/rabia807"
LINKEDIN = "https://www.linkedin.com/in/rabia-bashir-7a0b5938b/"
FIVERR = "https://www.fiverr.com/rabia807"

projects = [
    {
        "title": "Sales & Marketing Analytics with Python",
        "summary": "Explores sales performance, marketing spend, conversion metrics, product and regional results, and campaign ROAS through Python analysis and a Streamlit dashboard.",
        "tools": "Python · pandas · Matplotlib · Streamlit",
        "url": f"{GITHUB}/Sales-Marketing-with-Python",
        "type": "Business analytics",
    },
    {
        "title": "Statistical Analysis of Pakistan Economic Indicators",
        "summary": "An R Shiny application exploring World Bank indicators with descriptive statistics, Pearson correlation, exploratory regression, and linear trend analysis.",
        "tools": "R · Shiny · World Bank WDI · Statistical analysis",
        "url": f"{GITHUB}/Statistical-Analysis-of-Pakistan-Economic-Indicators",
        "type": "Statistical research",
    },
    {
        "title": "Bayesian Simulation-Based Inference",
        "summary": "An educational simulation-based inference project that trains a neural network to approximate posterior distributions for a Gaussian model.",
        "tools": "Python · NumPy · PyTorch · Bayesian statistics",
        "url": f"{GITHUB}/bayesian-simulation-inference",
        "type": "Statistical computing",
    },
    {
        "title": "Customer Churn Analysis with Python",
        "summary": "A reproducible synthetic-data classification workflow comparing a majority-class baseline with logistic regression and evaluating held-out predictions.",
        "tools": "Python · pandas · scikit-learn · Matplotlib",
        "url": f"{GITHUB}/Sales-Marketing-with-Python/tree/main/customer-churn-analysis",
        "type": "Predictive analytics",
    },
]

st.markdown("""
<div class="hero">
  <div class="kicker">M.Phil. Statistics · Data Analytics · Research</div>
  <h1>Turning data into<br>clear, useful insights.</h1>
  <p>I'm Rabia Bashir. I am interested in applying statistical thinking, analytical methods, and data visualization to business and research questions.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
left, right = st.columns([1, 2], gap="large")
with left:
    st.markdown("### Rabia Bashir")
    st.markdown("**M.Phil. Statistics**")
    st.link_button("View GitHub profile ↗", GITHUB, use_container_width=True)
    st.link_button("Connect on LinkedIn ↗", LINKEDIN, use_container_width=True)
with right:
    st.markdown('<div class="kicker" style="color:#6257dc">Professional focus</div>', unsafe_allow_html=True)
    st.header("Statistics meets practical analytics")
    st.markdown(
        '<p class="muted">My interests include statistical analysis, quantitative research, predictive modelling, forecasting, and communicating findings clearly. The projects below provide examples of my work and learning in these areas.</p>',
        unsafe_allow_html=True,
    )

st.write("")
st.markdown('<div class="kicker" style="color:#6257dc">Selected work</div>', unsafe_allow_html=True)
st.header("Portfolio projects")
for start in range(0, len(projects), 2):
    cols = st.columns(2, gap="medium")
    for col, project in zip(cols, projects[start:start + 2]):
        with col:
            st.markdown(
                f'<div class="project"><div class="kicker" style="color:#6257dc">{project["type"]}</div>'
                f'<h3>{project["title"]}</h3><p class="muted">{project["summary"]}</p>'
                f'<span class="tag">{project["tools"]}</span></div>',
                unsafe_allow_html=True,
            )
            st.link_button("View project ↗", project["url"], use_container_width=True)

st.write("")
st.markdown('<div class="kicker" style="color:#6257dc">Tools and methods</div>', unsafe_allow_html=True)
st.header("Areas of interest")
st.markdown(
    "".join(
        f'<span class="tag">{tool}</span>'
        for tool in [
            "Statistics",
            "Python",
            "R",
            "Power BI",
            "Excel",
            "SPSS",
            "Pandas",
            "Data Visualization",
            "Regression",
            "Time Series",
            "Forecasting",
            "Research Analytics",
        ]
    ),
    unsafe_allow_html=True,
)

st.write("")
st.markdown('<div class="kicker" style="color:#6257dc">Opportunities</div>', unsafe_allow_html=True)
st.header("Open to relevant opportunities")
st.markdown(
    '<p class="muted">Interested in suitable Data Analyst, Statistical Analyst, Research Analyst, Research Assistant, and junior Business Intelligence opportunities, including remote roles where applicants based in Pakistan are eligible.</p>',
    unsafe_allow_html=True,
)
contact_a, contact_b, contact_c = st.columns(3)
with contact_a:
    st.link_button("GitHub ↗", GITHUB, use_container_width=True)
with contact_b:
    st.link_button("LinkedIn ↗", LINKEDIN, use_container_width=True)
with contact_c:
    st.link_button("Fiverr ↗", FIVERR, use_container_width=True)

st.divider()
st.caption("Rabia Bashir · M.Phil. Statistics · Data Analytics & Research")
st.caption("Project datasets and results are described in their respective repositories. Synthetic demonstration data should not be interpreted as real client or business data.")
