import streamlit as st

st.set_page_config(page_title="Class 2 Computer", page_icon="💻", layout="wide")

st.title("💻 Class 2 Computer Studies – Comprehensive Topic Coverage Plan")

st.markdown("""
## Goal

The aim of Class 2 Computer Studies is to help children:

- Understand basic computer concepts
- Identify input and output devices
- Use keyboard and mouse confidently
- Create drawings in Paint
- Save and open files
- Build healthy computer habits
""")

st.header("Curriculum Structure")

st.markdown("""
1. Computer – An Electronic Device  
2. Role of Computers  
3. Input and Output Devices  
4. Keyboard – Special Keys  
5. Mouse – An Input Device  
6. Introduction to Paint  
7. File Management – An Introduction  
""")

sections = {
    "Computer – An Electronic Device": [
        "What is a computer?",
        "IPO cycle: Input, Process, Output",
        "Human vs computer",
        "Advantages of computers",
        "Disadvantages of computers",
        "Healthy computer habits"
    ],
    "Role of Computers": [
        "Computers at home",
        "Computers at school",
        "Computers in offices",
        "Computers in shops",
        "Computers in hospitals",
        "Computers in banks",
        "Computers in learning"
    ],
    "Input and Output Devices": [
        "Keyboard",
        "Mouse",
        "Microphone",
        "Scanner",
        "Monitor",
        "Printer",
        "Speakers",
        "Projector",
        "Pen drive",
        "CD"
    ],
    "Keyboard – Special Keys": [
        "Alphabet keys",
        "Number keys",
        "Enter key",
        "Spacebar",
        "Backspace",
        "Delete",
        "Shift",
        "Caps Lock",
        "Arrow keys",
        "Punctuation keys"
    ],
    "Mouse – An Input Device": [
        "Parts of mouse",
        "Click",
        "Double click",
        "Right click",
        "Drag and drop",
        "Scroll",
        "Mouse in games and drawing"
    ],
    "Introduction to Paint": [
        "Opening Paint",
        "Paint window",
        "Minimize, maximize and close",
        "Pencil tool",
        "Brush tool",
        "Eraser tool",
        "Fill colour",
        "Shape tools",
        "Drawing pictures",
        "Saving and opening files"
    ],
    "File Management": [
        "What is a file?",
        "Why save files?",
        "Naming files",
        "Saving files",
        "Opening saved files",
        "Basic folder awareness"
    ]
}

for section, items in sections.items():
    with st.expander(section, expanded=section == "Computer – An Electronic Device"):
        for item in items:
            st.markdown(f"- {item}")

st.header("Suggested Yearly Flow")

st.table({
    "Month": [
        "Month 1", "Month 2", "Month 3", "Month 4", "Month 5",
        "Month 6", "Month 7", "Month 8", "Month 9"
    ],
    "Topic": [
        "Computer as an Electronic Device",
        "Role of Computers",
        "Input & Output Devices",
        "Keyboard Skills",
        "Mouse Skills",
        "Introduction to Paint",
        "Paint Practice & Projects",
        "File Management",
        "Revision + Practical Activities"
    ]
})

st.header("Project Ideas")

st.markdown("""
1. My Computer Poster  
2. Input vs Output Chart  
3. Keyboard Drawing Activity  
4. Mouse Drag-and-Drop Practice  
5. Digital Greeting Card in Paint  
6. My Favourite Place Drawing in Paint  
7. Save and Open My Artwork Activity  
""")