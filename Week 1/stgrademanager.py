import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Grade Management System")

# Session state
if "students" not in st.session_state:
    st.session_state.students = []


def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Sidebar
st.sidebar.header("Add Student")

name = st.sidebar.text_input("Student Name")
mark = st.sidebar.slider("Marks", 0, 100, 50)

if st.sidebar.button("Add Student"):
    if name.strip():
        st.session_state.students.append({
            "Name": name,
            "Mark": mark,
            "Grade": get_grade(mark)
        })
        st.sidebar.success("Student added!")
    else:
        st.sidebar.error("Enter a valid name.")


if st.session_state.students:

    df = pd.DataFrame(st.session_state.students)

    avg = df["Mark"].mean()
    highest = df["Mark"].max()
    lowest = df["Mark"].min()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Students", len(df))
    c2.metric("Average", f"{avg:.1f}")
    c3.metric("Highest", highest)
    c4.metric("Lowest", lowest)

    st.divider()

    st.subheader("Student Records")
    st.dataframe(df, use_container_width=True)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Marks")
        st.bar_chart(df.set_index("Name")["Mark"])

    with col2:
        st.subheader("Grade Distribution")
        grade_counts = df["Grade"].value_counts()
        st.bar_chart(grade_counts)

    st.divider()

    st.subheader("Statistics")

    st.write(df["Mark"].describe())

    topper = df.loc[df["Mark"].idxmax()]

    st.success(
        f"🏆 Topper: {topper['Name']} "
        f"({topper['Mark']} Marks - Grade {topper['Grade']})"
    )

else:
    st.info("No students added yet.")