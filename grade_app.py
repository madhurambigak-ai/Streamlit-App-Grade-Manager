
import streamlit as st
import pandas as pd
import html

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #FFFFFF !important;
    color: #292044 !important;
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding: 1rem 2rem 1rem !important;
}

/* Header */
.hero {
    background: linear-gradient(110deg, #5B3CC4, #8B5CF6, #C084FC);
    padding: 20px 28px;
    border-radius: 16px;
    margin-bottom: 18px;
}

.hero h1 {
    color: white !important;
    font-size: 27px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #F3E8FF !important;
    font-size: 13px;
    margin: 5px 0 0;
}

/* Column panels */
.panel {
    background: #FFFFFF;
    border: 1px solid #E9DDFC;
    border-radius: 15px;
    padding: 16px;
    box-shadow: 0 3px 12px rgba(91, 60, 196, 0.06);
    min-height: 100%;
}

.panel-title {
    color: #5533A5;
    font-size: 19px;
    font-weight: 800;
    margin-bottom: 4px;
}

.panel-subtitle {
    color: #81739D;
    font-size: 12px;
    margin-bottom: 14px;
}

/* Labels */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
label {
    color: #49366F !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}

/* Light purple inputs */
.stTextInput input,
.stNumberInput input {
    background-color: #F3EEFF !important;
    color: #30204F !important;
    -webkit-text-fill-color: #30204F !important;
    border: 1px solid #D8C7FA !important;
    border-radius: 9px !important;
    min-height: 40px;
}

.stTextInput input::placeholder {
    color: #9B8AB8 !important;
    -webkit-text-fill-color: #9B8AB8 !important;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] {
    background: #F3EEFF !important;
    border: 1px solid #D8C7FA !important;
    border-radius: 9px !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #30204F !important;
}

/* Form */
div[data-testid="stForm"] {
    background: #FAF8FF !important;
    border: 1px solid #E9DDFC !important;
    border-radius: 12px;
    padding: 16px;
}

/* Buttons */
.stFormSubmitButton button,
.stButton button {
    background: linear-gradient(90deg, #6D42D8, #965FEA) !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    min-height: 40px;
}

.stFormSubmitButton button:hover,
.stButton button:hover {
    background: #5932B5 !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #F4F0FF !important;
    border: 1px solid #E2D5FF;
    border-radius: 12px;
    padding: 12px;
    min-width: 0;
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #6B5596 !important;
    font-size: 12px !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div {
    color: #5B35B5 !important;
    font-size: 25px !important;
    font-weight: 800 !important;
}

/* Latest result */
.result-card {
    background: linear-gradient(110deg, #EDE9FE, #FCE7F3);
    border: 1px solid #DDD0FF;
    border-radius: 12px;
    padding: 14px;
    margin: 8px 0 12px;
}

.result-card h3 {
    color: #5533A5 !important;
    font-size: 17px;
    margin: 0 0 8px;
}

.result-card p {
    color: #49366F !important;
    font-size: 13px;
    margin: 3px 0;
}

.result-grade {
    color: #7C3AED !important;
    font-size: 25px;
    font-weight: 800;
}

/* Table */
[data-testid="stDataFrame"] {
    border: 1px solid #E4D9F7;
    border-radius: 9px;
}

/* Small text */
.small-heading {
    color: #5533A5;
    font-size: 16px;
    font-weight: 800;
    margin: 12px 0 7px;
}

/* Footer */
.footer {
    text-align: center;
    color: #9A8DB2;
    font-size: 11px;
    padding: 10px;
}

/* Compact spacing */
div[data-testid="stVerticalBlock"] {
    gap: 0.55rem;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------
# GRADE CALCULATION
# --------------------------------

def get_grade(mark):
    if 90 <= mark <= 100:
        return "A"
    elif 80 <= mark <= 89:
        return "B"
    elif 70 <= mark <= 79:
        return "C"
    elif 60 <= mark <= 69:
        return "D"
    else:
        return "E"


# --------------------------------
# SESSION STATE
# --------------------------------

if "students" not in st.session_state:
    st.session_state.students = []

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None


# --------------------------------
# HEADER
# --------------------------------

st.markdown("""
<div class="hero">
    <h1>🎓 Student Grade Manager</h1>
    <p>Manage student information, calculate grades and monitor class performance.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------
# MAIN TWO-COLUMN LAYOUT
# --------------------------------

left, right = st.columns([0.36, 0.64], gap="medium")


# ==============================================
# LEFT SIDE - STUDENT INPUT
# ==============================================

with left:

    st.markdown("""
    <div class="panel-title">➕ Add New Student</div>
    <div class="panel-subtitle">Enter student details below.</div>
    """, unsafe_allow_html=True)

    with st.form("student_form", clear_on_submit=True):

        name = st.text_input(
            "Student Name",
            placeholder="Enter full name"
        )

        subject = st.selectbox(
            "Subject",
            [
                "Mathematics",
                "Science",
                "English",
                "Computer Science",
                "Social Studies"
            ]
        )

        mark = st.number_input(
            "Student Mark",
            min_value=0,
            max_value=100,
            value=0,
            step=1
        )

        submitted = st.form_submit_button(
            "✨ Calculate & Add Student",
            use_container_width=True
        )

        if submitted:

            if not name.strip():
                st.error("Please enter the student name.")

            else:
                student = {
                    "Name": name.strip(),
                    "Subject": subject,
                    "Mark": int(mark),
                    "Grade": get_grade(int(mark))
                }

                st.session_state.students.append(student)
                st.session_state.latest_result = student.copy()

                st.success("Student added successfully!")


    # Latest result on left, too, when no space on right
    st.markdown("""
    <div style="background:#F3EEFF; padding:12px;
                border-radius:10px; margin-top:12px;">
        <div style="color:#6541B5;font-weight:700;font-size:13px;">
            💡 Grading Scale
        </div>
        <div style="color:#66577D;font-size:12px;line-height:1.8;">
            A: 90–100 &nbsp; | &nbsp; B: 80–89<br>
            C: 70–79 &nbsp; | &nbsp; D: 60–69<br>
            E: Below 60
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==============================================
# RIGHT SIDE - RESULTS AND DASHBOARD
# ==============================================

with right:

    students = st.session_state.students

    if students:
        marks = [s["Mark"] for s in students]
        average = sum(marks) / len(marks)
        highest = max(marks)
        lowest = min(marks)
    else:
        average = highest = lowest = 0

    st.markdown("""
    <div class="panel-title">📊 Class Overview</div>
    <div class="panel-subtitle">Real-time academic performance summary.</div>
    """, unsafe_allow_html=True)

    # Metrics - two rows
    m1, m2 = st.columns(2)

    with m1:
        st.metric("👨‍🎓 Total Students", len(students))

    with m2:
        st.metric("📈 Class Average", f"{average:.2f}%")

    m3, m4 = st.columns(2)

    with m3:
        st.metric("🏆 Highest Mark", highest)

    with m4:
        st.metric("📉 Lowest Mark", lowest)


    # Latest calculated result
    latest = st.session_state.latest_result

    if latest:
        safe_name = html.escape(latest["Name"])
        safe_subject = html.escape(latest["Subject"])

        st.markdown(f"""
        <div class="result-card">
            <h3>✨ Latest Student Result</h3>
            <p><b>Student:</b> {safe_name}</p>
            <p><b>Subject:</b> {safe_subject}</p>
            <p><b>Marks:</b> {latest["Mark"]}/100</p>
            <div class="result-grade">Grade: {latest["Grade"]}</div>
        </div>
        """, unsafe_allow_html=True)


    # Student records
    st.markdown(
        '<div class="small-heading">📋 Student Records</div>',
        unsafe_allow_html=True
    )

    if students:

        df = pd.DataFrame(students)

        # Compact table: expands with rows rather than adding a scrollbar
        table_height = min(230, 38 + len(df) * 35)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            height=table_height,
            column_config={
                "Name": st.column_config.TextColumn("Student"),
                "Subject": st.column_config.TextColumn("Subject"),
                "Mark": st.column_config.NumberColumn(
                    "Marks",
                    format="%d/100"
                ),
                "Grade": st.column_config.TextColumn("Grade")
            }
        )

        # Compact grade summary
        counts = (
            df["Grade"]
            .value_counts()
            .reindex(["A", "B", "C", "D", "E"], fill_value=0)
        )

        grade_summary = "  |  ".join(
            f"{grade}: {count}"
            for grade, count in counts.items()
        )

        st.caption("Grade distribution: " + grade_summary)

        if st.button("🗑️ Clear All Records", use_container_width=True):
            st.session_state.students = []
            st.session_state.latest_result = None
            st.rerun()

    else:
        st.info("Your student results will appear here after adding a student.")


# --------------------------------
# FOOTER
# --------------------------------

st.markdown("""
<div class="footer">
    🎓 Student Grade Manager | Python & Streamlit | Week 1 - Day 4
</div>
""", unsafe_allow_html=True)
