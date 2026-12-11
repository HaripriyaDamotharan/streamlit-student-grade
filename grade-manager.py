
"""Student Grade Manager - Professional Streamlit Application."""

import html
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# 2. CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F4F7FB !important;
    color: #1E293B !important;
}

[data-testid="stAppViewContainer"] {
    background-color: #F4F7FB !important;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* General text */
.stMarkdown,
.stMarkdown p,
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #334155 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {
    color: #1E293B !important;
}

section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #64748B !important;
}

/* Sidebar heading */
.sidebar-heading {
    color: #14213D !important;
    font-size: 21px;
    font-weight: 800;
    margin-bottom: 5px;
}

.sidebar-description {
    color: #64748B !important;
    font-size: 13px;
}

/* Grading scale */
.grade-scale {
    background-color: #F1F5F9;
    padding: 13px 15px;
    border-radius: 10px;
    margin-bottom: 10px;
    color: #334155 !important;
    font-size: 14px;
}

.grade-scale b {
    color: #14213D !important;
    font-weight: 800;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #14213D, #244B83);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 28px;
}

.hero-label {
    color: #B9D4FF !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 36px;
    font-weight: 750;
    margin: 10px 0;
}

.hero p {
    color: #E2EAF6 !important;
    font-size: 15px;
    margin-bottom: 0;
}

/* Section headings */
.section-title {
    color: #14213D !important;
    font-size: 21px;
    font-weight: 750;
    margin-top: 15px;
    margin-bottom: 5px;
}

.section-description {
    color: #475569 !important;
    font-size: 14px;
    margin-bottom: 18px;
}

/* Input labels */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p {
    color: #1E293B !important;
    font-weight: 650 !important;
}

/* Input fields */
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 9px;
}

div[data-testid="stTextInput"] input::placeholder {
    color: #64748B !important;
    opacity: 1;
}

/* Form */
div[data-testid="stForm"] {
    background-color: #FFFFFF !important;
    padding: 22px;
    border: 1px solid #DCE4EF;
    border-radius: 15px;
}

/* Buttons */
div[data-testid="stButton"] button,
div[data-testid="stFormSubmitButton"] button {
    border-radius: 9px;
    font-weight: 650;
    min-height: 42px;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 20px;
    border: 1px solid #DCE4EF;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(20, 33, 61, 0.05);
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #475569 !important;
    font-weight: 700 !important;
}

div[data-testid="stMetricValue"] {
    color: #14213D !important;
    font-weight: 800 !important;
}

/* Results table */
.results-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    overflow: hidden;
}

.results-table th {
    background-color: #DCE6F2 !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    font-weight: 800 !important;
    font-size: 15px;
    text-align: left;
    padding: 16px;
    border-bottom: 2px solid #CBD5E1;
}

.results-table td {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
    font-size: 15px;
    font-weight: 600 !important;
    padding: 16px;
    border-bottom: 1px solid #CBD5E1;
}

.results-table tbody tr:nth-child(even) td {
    background-color: #F1F5F9 !important;
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
}

.results-table tbody tr:hover td {
    background-color: #DBEAFE !important;
    color: #0F172A !important;
}

.results-table tbody tr:last-child td {
    border-bottom: none;
}

/* Grade badges */
.grade-badge {
    display: inline-block;
    padding: 5px 13px;
    border-radius: 20px;
    font-weight: 800 !important;
    font-size: 13px;
}

.grade-a {
    background-color: #DCFCE7 !important;
    color: #166534 !important;
    -webkit-text-fill-color: #166534 !important;
}

.grade-b {
    background-color: #DBEAFE !important;
    color: #1D4ED8 !important;
    -webkit-text-fill-color: #1D4ED8 !important;
}

.grade-c {
    background-color: #FEF3C7 !important;
    color: #92400E !important;
    -webkit-text-fill-color: #92400E !important;
}

.grade-d {
    background-color: #FFEDD5 !important;
    color: #9A3412 !important;
    -webkit-text-fill-color: #9A3412 !important;
}

.grade-e {
    background-color: #FEE2E2 !important;
    color: #991B1B !important;
    -webkit-text-fill-color: #991B1B !important;
}

/* Table caption */
.table-caption {
    color: #475569 !important;
    font-size: 13px;
    font-weight: 600;
    margin-top: 12px;
}

/* Dividers */
hr {
    border-color: #DCE4EF !important;
}

/* Footer */
.footer {
    color: #64748B !important;
    text-align: center;
    font-size: 12px;
    padding-top: 35px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. GRADE CALCULATION
# --------------------------------------------------

def get_grade(mark):
    """Return the letter grade for a mark from 0 to 100."""

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"

    return "E"


def format_mark(mark):
    """Format marks without unnecessary trailing zeroes."""

    return f"{mark:g}"


# --------------------------------------------------
# 4. SESSION STATE
# --------------------------------------------------

# Store student records across Streamlit reruns.

if "students" not in st.session_state:
    st.session_state.students = []


# --------------------------------------------------
# 5. SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        '<div class="sidebar-heading">🎓 Grade Manager</div>'
        '<div class="sidebar-description">'
        'Student performance dashboard'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Grading Scale")

    st.markdown(
        '<div class="grade-scale"><b>A</b> &nbsp; 90 - 100</div>'
        '<div class="grade-scale"><b>B</b> &nbsp; 80 - 89</div>'
        '<div class="grade-scale"><b>C</b> &nbsp; 70 - 79</div>'
        '<div class="grade-scale"><b>D</b> &nbsp; 60 - 69</div>'
        '<div class="grade-scale"><b>E</b> &nbsp; Below 60</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Class Overview")

    st.write(
        f"Total students: **{len(st.session_state.students)}**"
    )

    if st.button(
        "🗑️ Clear All Records",
        use_container_width=True
    ):
        st.session_state.students = []
        st.rerun()


# --------------------------------------------------
# 6. MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="hero">'
    '<div class="hero-label">Academic Performance Dashboard</div>'
    '<h1>Student Grade Manager</h1>'
    '<p>Manage student marks, calculate grades and monitor '
    'classroom performance in one place.</p>'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# 7. ADD STUDENT FORM
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Add New Student</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Enter student details below to calculate and save their grade.'
    '</div>',
    unsafe_allow_html=True
)

with st.form("add_student_form", clear_on_submit=True):

    col1, col2 = st.columns([2, 1])

    with col1:
        name = st.text_input(
            "Student Name",
            placeholder="Enter student name..."
        )

    with col2:
        mark = st.number_input(
            "Student Mark",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            step=0.5,
            format="%.2f"
        )

    submitted = st.form_submit_button(
        "➕ Add Student",
        type="primary",
        use_container_width=True
    )


# Process form submission

if submitted:

    clean_name = name.strip()

    if not clean_name:

        st.error("Student name cannot be empty.")

    elif not 0 <= mark <= 100:

        st.error("Please enter a mark between 0 and 100.")

    else:

        grade = get_grade(mark)

        student = {
            "name": clean_name,
            "mark": mark,
            "grade": grade
        }

        st.session_state.students.append(student)

        st.success(
            f"{clean_name} added successfully! Grade: {grade}"
        )


# --------------------------------------------------
# 8. STUDENT RESULTS TABLE
# --------------------------------------------------

st.divider()

st.markdown(
    '<div class="section-title">Student Results</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'View all registered students and their calculated grades.'
    '</div>',
    unsafe_allow_html=True
)

if st.session_state.students:

    # Build table rows without leading whitespace.
    table_rows = []

    for student in st.session_state.students:

        grade = student["grade"]

        grade_class = f"grade-{grade.lower()}"

        # Escape names so user input is not interpreted as HTML.
        safe_name = html.escape(student["name"])

        mark_text = format_mark(student["mark"])

        row = (
            f'<tr>'
            f'<td>{safe_name}</td>'
            f'<td>{mark_text}</td>'
            f'<td><span class="grade-badge {grade_class}">'
            f'{grade}</span></td>'
            f'</tr>'
        )

        table_rows.append(row)

    # Construct the complete HTML table.
    # No indentation is added, so Markdown will not treat it as code.
    table_html = (
        '<table class="results-table">'
        '<thead>'
        '<tr>'
        '<th>Student Name</th>'
        '<th>Mark</th>'
        '<th>Grade</th>'
        '</tr>'
        '</thead>'
        '<tbody>'
        + "".join(table_rows)
        + '</tbody>'
        '</table>'
    )

    # Display the actual HTML table.
    st.markdown(
        table_html,
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="table-caption">'
        f'Showing {len(st.session_state.students)} student record(s)'
        f'</div>',
        unsafe_allow_html=True
    )

else:

    st.info(
        "No student records available yet. "
        "Use the form above to add your first student."
    )


# --------------------------------------------------
# 9. CLASS PERFORMANCE METRICS
# --------------------------------------------------

st.divider()

st.markdown(
    '<div class="section-title">Class Performance</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Overall statistics based on all registered students.'
    '</div>',
    unsafe_allow_html=True
)

if st.session_state.students:

    marks = [
        student["mark"]
        for student in st.session_state.students
    ]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric(
            label="📊 Class Average",
            value=f"{average:.1f}"
        )

    with metric2:
        st.metric(
            label="🏆 Highest Mark",
            value=format_mark(highest)
        )

    with metric3:
        st.metric(
            label="📉 Lowest Mark",
            value=format_mark(lowest)
        )

else:

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric("Class Average", "--")
    metric2.metric("Highest Mark", "--")
    metric3.metric("Lowest Mark", "--")


# --------------------------------------------------
# 10. FOOTER
# --------------------------------------------------

st.markdown(
    '<div class="footer">'
    'STUDENT GRADE MANAGER &nbsp; | &nbsp; '
    'Built with Python and Streamlit'
    '</div>',
    unsafe_allow_html=True
)
