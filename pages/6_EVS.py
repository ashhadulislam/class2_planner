import streamlit as st

st.set_page_config(page_title="Class 2 EVS", page_icon="🌱", layout="wide")

st.title("🌱 Class 2 EVS – Comprehensive Topic Coverage Plan")

st.markdown("""
## Goal

The aim of Class 2 EVS is to help children:

- Understand themselves and the world around them
- Develop curiosity and observation skills
- Learn about health, safety, environment, and relationships
- Appreciate diversity in people, food, homes, clothing, plants, and animals
- Develop care, empathy, cooperation, and responsible habits
""")

st.header("Curriculum Structure")

st.markdown("""
1. About Me  
2. Others in My World  
3. Food  
4. Water  
5. Shelter  
6. Clothing  
7. Air  
8. Clean, Safe and Healthy Living  
9. Places in the Neighbourhood  
10. Plants  
11. Animals  
12. Transport  
13. Communication  
14. The World Around Me  
15. Time, Space and Direction  
""")

sections = {
    "About Me": [
        "Knowing myself",
        "My body",
        "Sense organs",
        "Care of body parts",
        "Feelings and emotions"
    ],
    "Others in My World": [
        "Family and relationships",
        "Family roles",
        "Festivals and celebrations",
        "Pets and caring for animals",
        "Indoor and outdoor games"
    ],
    "Food": [
        "Why we need food",
        "Energy giving food",
        "Body building food",
        "Protective food",
        "Food from plants",
        "Food from animals",
        "Healthy food and junk food",
        "Respect for food"
    ],
    "Water": [
        "Importance of water",
        "Natural sources of water",
        "Man-made sources of water",
        "Clean drinking water",
        "Water pollution",
        "Saving water"
    ],
    "Shelter": [
        "Types of houses",
        "Why houses differ",
        "Materials used for houses",
        "Care of house",
        "Cleanliness and ventilation"
    ],
    "Clothing": [
        "Why we wear clothes",
        "Cotton, silk and wool",
        "Man-made fibres",
        "Clothes for seasons",
        "Care of clothes"
    ],
    "Air": [
        "Importance of air",
        "Properties of air",
        "Air pollution",
        "Prevention of air pollution",
        "Air-borne diseases"
    ],
    "Clean, Safe and Healthy Living": [
        "Personal hygiene",
        "Clean surroundings",
        "Use of dustbins",
        "Exercise and yoga",
        "Outdoor games",
        "Safety at home",
        "Good touch and bad touch"
    ],
    "Neighbourhood": [
        "Hospital",
        "Police station",
        "Post office",
        "Market",
        "School",
        "Fire station",
        "Community helpers",
        "Emergency services"
    ],
    "Plants": [
        "Parts of a plant",
        "Types of plants",
        "Uses of plants",
        "Medicinal plants",
        "Plant care"
    ],
    "Animals": [
        "Characteristics of animals",
        "Animal homes",
        "Habitats",
        "Pet care",
        "Butterfly life cycle"
    ],
    "Transport": [
        "Land transport",
        "Water transport",
        "Air transport",
        "Fuel types",
        "Traffic problems",
        "Saving fuel"
    ],
    "Communication": [
        "Letters",
        "Newspapers",
        "Phone",
        "Mobile",
        "Email",
        "Internet",
        "Responsible use"
    ],
    "The World Around Me": [
        "Morning sky",
        "Afternoon sky",
        "Night sky",
        "Sun",
        "Moon",
        "Stars",
        "Weather",
        "Day and night"
    ],
    "Time, Space and Direction": [
        "Today, yesterday and tomorrow",
        "Morning, afternoon, evening and night",
        "Left and right",
        "Up and down",
        "Near and far",
        "On, in, under, above and below",
        "Simple route maps"
    ]
}

for section, items in sections.items():
    with st.expander(section, expanded=section == "About Me"):
        for item in items:
            st.markdown(f"- {item}")

st.header("Suggested Yearly Flow")

st.table({
    "Month": [
        "Month 1", "Month 2", "Month 3", "Month 4", "Month 5", "Month 6",
        "Month 7", "Month 8", "Month 9", "Month 10", "Month 11", "Month 12"
    ],
    "Topics": [
        "About Me",
        "Others in My World",
        "Food",
        "Water + Shelter",
        "Clothing + Air",
        "Cleanliness & Safety",
        "Neighbourhood",
        "Plants",
        "Animals",
        "Transport",
        "Communication + World Around Me",
        "Time, Space & Revision"
    ]
})

st.header("Suggested Projects")

st.markdown("""
1. My Family Tree  
2. Healthy Food Chart  
3. Save Water Poster  
4. Model of My House  
5. Plant Care Journal  
6. Community Helpers Scrapbook  
7. Transport Sorting Project  
8. Sky Observation Diary  
9. Animal Habitat Chart  
10. Neighbourhood Map  
""")import streamlit as st

st.set_page_config(page_title="Class 2 EVS", page_icon="🌱", layout="wide")

st.title("🌱 Class 2 EVS – Comprehensive Topic Coverage Plan")

st.markdown("""
## Goal

The aim of Class 2 EVS is to help children:

- Understand themselves and the world around them
- Develop curiosity and observation skills
- Learn about health, safety, environment, and relationships
- Appreciate diversity in people, food, homes, clothing, plants, and animals
- Develop care, empathy, cooperation, and responsible habits
""")

st.header("Curriculum Structure")

st.markdown("""
1. About Me  
2. Others in My World  
3. Food  
4. Water  
5. Shelter  
6. Clothing  
7. Air  
8. Clean, Safe and Healthy Living  
9. Places in the Neighbourhood  
10. Plants  
11. Animals  
12. Transport  
13. Communication  
14. The World Around Me  
15. Time, Space and Direction  
""")

sections = {
    "About Me": [
        "Knowing myself",
        "My body",
        "Sense organs",
        "Care of body parts",
        "Feelings and emotions"
    ],
    "Others in My World": [
        "Family and relationships",
        "Family roles",
        "Festivals and celebrations",
        "Pets and caring for animals",
        "Indoor and outdoor games"
    ],
    "Food": [
        "Why we need food",
        "Energy giving food",
        "Body building food",
        "Protective food",
        "Food from plants",
        "Food from animals",
        "Healthy food and junk food",
        "Respect for food"
    ],
    "Water": [
        "Importance of water",
        "Natural sources of water",
        "Man-made sources of water",
        "Clean drinking water",
        "Water pollution",
        "Saving water"
    ],
    "Shelter": [
        "Types of houses",
        "Why houses differ",
        "Materials used for houses",
        "Care of house",
        "Cleanliness and ventilation"
    ],
    "Clothing": [
        "Why we wear clothes",
        "Cotton, silk and wool",
        "Man-made fibres",
        "Clothes for seasons",
        "Care of clothes"
    ],
    "Air": [
        "Importance of air",
        "Properties of air",
        "Air pollution",
        "Prevention of air pollution",
        "Air-borne diseases"
    ],
    "Clean, Safe and Healthy Living": [
        "Personal hygiene",
        "Clean surroundings",
        "Use of dustbins",
        "Exercise and yoga",
        "Outdoor games",
        "Safety at home",
        "Good touch and bad touch"
    ],
    "Neighbourhood": [
        "Hospital",
        "Police station",
        "Post office",
        "Market",
        "School",
        "Fire station",
        "Community helpers",
        "Emergency services"
    ],
    "Plants": [
        "Parts of a plant",
        "Types of plants",
        "Uses of plants",
        "Medicinal plants",
        "Plant care"
    ],
    "Animals": [
        "Characteristics of animals",
        "Animal homes",
        "Habitats",
        "Pet care",
        "Butterfly life cycle"
    ],
    "Transport": [
        "Land transport",
        "Water transport",
        "Air transport",
        "Fuel types",
        "Traffic problems",
        "Saving fuel"
    ],
    "Communication": [
        "Letters",
        "Newspapers",
        "Phone",
        "Mobile",
        "Email",
        "Internet",
        "Responsible use"
    ],
    "The World Around Me": [
        "Morning sky",
        "Afternoon sky",
        "Night sky",
        "Sun",
        "Moon",
        "Stars",
        "Weather",
        "Day and night"
    ],
    "Time, Space and Direction": [
        "Today, yesterday and tomorrow",
        "Morning, afternoon, evening and night",
        "Left and right",
        "Up and down",
        "Near and far",
        "On, in, under, above and below",
        "Simple route maps"
    ]
}

for section, items in sections.items():
    with st.expander(section, expanded=section == "About Me"):
        for item in items:
            st.markdown(f"- {item}")

st.header("Suggested Yearly Flow")

st.table({
    "Month": [
        "Month 1", "Month 2", "Month 3", "Month 4", "Month 5", "Month 6",
        "Month 7", "Month 8", "Month 9", "Month 10", "Month 11", "Month 12"
    ],
    "Topics": [
        "About Me",
        "Others in My World",
        "Food",
        "Water + Shelter",
        "Clothing + Air",
        "Cleanliness & Safety",
        "Neighbourhood",
        "Plants",
        "Animals",
        "Transport",
        "Communication + World Around Me",
        "Time, Space & Revision"
    ]
})

st.header("Suggested Projects")

st.markdown("""
1. My Family Tree  
2. Healthy Food Chart  
3. Save Water Poster  
4. Model of My House  
5. Plant Care Journal  
6. Community Helpers Scrapbook  
7. Transport Sorting Project  
8. Sky Observation Diary  
9. Animal Habitat Chart  
10. Neighbourhood Map  
""")