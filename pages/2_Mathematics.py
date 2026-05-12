import streamlit as st

st.set_page_config(page_title="Class 2 Mathematics", page_icon="🔢", layout="wide")

st.title("🔢 Class 2 Mathematics – Comprehensive Topic Coverage Plan")

st.markdown("""
## Goal

The aim of Class 2 Mathematics is to help children:

- Build strong number sense up to **999**
- Understand basic arithmetic operations
- Develop problem-solving through real-life situations
- Explore shapes and geometry
- Understand measurement
- Interpret simple data and patterns
""")

st.header("Curriculum Structure")

st.markdown("""
1. Numbers  
2. Number Operations  
3. Geometry  
4. Measurement  
5. Data Handling  
6. Patterns  
""")

topics = {
    "Theme 1: Numbers": [
        "Numbers up to 99 revision",
        "Three-digit numbers up to 999",
        "Number names",
        "Place value and face value",
        "Greatest and smallest numbers",
        "Comparing numbers",
        "Ascending and descending order"
    ],
    "Theme 2: Number Operations": [
        "Addition without regrouping",
        "Addition with regrouping",
        "Subtraction without borrowing",
        "Subtraction with borrowing",
        "Adding zero",
        "Subtracting zero",
        "Mental addition and subtraction",
        "Word problems",
        "Multiplication as repeated addition",
        "Tables of 2, 3, 4 and 5",
        "Division as equal sharing"
    ],
    "Theme 3: Geometry": [
        "2D shapes: circle, triangle, square, rectangle",
        "Sides and corners",
        "Straight and curved lines",
        "Horizontal, vertical and slanting lines",
        "3D shapes: cube, cuboid, cylinder, cone and sphere"
    ],
    "Theme 4: Measurement": [
        "Length using paper clips, sticks, pencils and hand spans",
        "Longer, shorter and equal",
        "Heavy and light",
        "Simple balance",
        "Capacity using cup, spoon, mug and bucket",
        "Days of the week",
        "Months of the year",
        "Before, after, yesterday and tomorrow"
    ],
    "Theme 5: Data Handling": [
        "Collect information",
        "Simple tables",
        "Reading charts",
        "Pictographs"
    ],
    "Theme 6: Patterns": [
        "Shape patterns",
        "Number patterns",
        "Skip counting",
        "Missing numbers",
        "Growing patterns"
    ]
}

for theme, items in topics.items():
    with st.expander(theme, expanded=theme == "Theme 1: Numbers"):
        for item in items:
            st.markdown(f"- {item}")

st.header("Suggested Yearly Flow")

st.table({
    "Month": [
        "Month 1", "Month 2", "Month 3", "Month 4", "Month 5", "Month 6",
        "Month 7", "Month 8", "Month 9", "Month 10", "Month 11", "Month 12"
    ],
    "Topics": [
        "Numbers to 99 Revision",
        "Numbers to 999",
        "Place Value & Comparison",
        "Addition",
        "Subtraction",
        "Word Problems",
        "Multiplication",
        "Division",
        "Geometry",
        "Measurement",
        "Data Handling",
        "Patterns & Revision"
    ]
})

st.header("Suggested Project Ideas")

st.markdown("""
1. My Number Book  
2. Shape Hunt at Home  
3. Class Survey Graph  
4. Measurement Around Me  
5. Money Play Shop  
6. Multiplication Skip Counting Chart  
7. Pattern Art Book  
8. Maths Scrapbook  
""")