import streamlit as st

st.set_page_config(page_title="Class 2 Arts", page_icon="🎨", layout="wide")

st.title("🎨 Class 2 Arts Education – Comprehensive Topic Coverage Plan")

st.markdown("""
## Goal

The aim of Class 2 Arts Education is to help children:

- Build observation and creativity
- Understand form, colour and texture
- Use tools and techniques safely
- Develop art vocabulary
- Appreciate nature and artwork
""")

st.header("Curriculum Structure")

st.markdown("""
1. Form  
2. Colour  
3. Texture  
4. Composition  
5. Tools and Techniques  
6. Art Vocabulary  
7. Art Appreciation  
""")

sections = {
    "Form": [
        "Straight, curved, vertical, horizontal and zig-zag lines",
        "Circle, square, rectangle, triangle and oval",
        "Big, small, tall, short, huge and tiny",
        "Natural forms",
        "Man-made forms"
    ],
    "Colour": [
        "Primary colours",
        "Colours in nature",
        "Colour mixing",
        "Secondary colours",
        "Light and dark shades",
        "Rangoli",
        "Colour collage"
    ],
    "Texture": [
        "Soft, rough, smooth, hard and grainy textures",
        "Texture in nature",
        "Texture rubbing",
        "Sand painting",
        "Leaf printing",
        "Fabric collage",
        "Clay impressions"
    ],
    "Composition": [
        "Arranging objects in 2D space",
        "Arranging objects in 3D space",
        "Theme-based drawing",
        "Patterns",
        "Borders",
        "Rangoli design"
    ],
    "Tools and Techniques": [
        "Pencil, crayons, chalk and markers",
        "Brushes and sponge",
        "Finger painting",
        "Thumb printing",
        "Potato printing",
        "Leaf printing",
        "Paper folding",
        "Clay modelling",
        "Mask making",
        "Puppets"
    ],
    "Art Vocabulary": [
        "Names of tools",
        "Names of techniques",
        "Colour words",
        "Texture words",
        "Shape words",
        "Appreciation words"
    ],
    "Art Appreciation": [
        "Observing nature",
        "Responding to artwork",
        "Appreciating classmates' work",
        "Pottery",
        "Toys",
        "Sculptures",
        "Crafts",
        "Museum and gallery awareness"
    ]
}

for section, items in sections.items():
    with st.expander(section, expanded=section == "Form"):
        for item in items:
            st.markdown(f"- {item}")

st.header("Suggested Monthly Flow")

st.table({
    "Month": [
        "Month 1", "Month 2", "Month 3", "Month 4", "Month 5",
        "Month 6", "Month 7", "Month 8", "Month 9"
    ],
    "Focus Area": [
        "Form",
        "Colour",
        "Texture",
        "Composition",
        "Tools & Techniques",
        "Tools & Techniques Continued",
        "Art Vocabulary",
        "Art Appreciation",
        "Revision + Portfolio + Exhibition"
    ]
})

st.header("End-of-Year Portfolio Checklist")

st.markdown("""
- 10–15 drawings  
- 5 colour experiments  
- 3 texture activities  
- 3 clay models  
- 2 paper craft projects  
- 2 printmaking projects  
- 1 Rangoli activity  
- 1 collage  
- 1 art scrapbook  
- 1 “My Favourite Artwork” reflection  
""")