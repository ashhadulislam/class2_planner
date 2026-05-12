import streamlit as st

st.set_page_config(page_title="Class 2 Hindi", page_icon="📙", layout="wide")

st.title("📙 Class 2 Hindi – Comprehensive Topic Coverage Plan")

st.markdown("""
## Goal

The aim of Class 2 Hindi is to help children:

- Listen and speak confidently
- Read simple Hindi text fluently
- Express thoughts orally and in writing
- Build vocabulary through stories, poems and riddles
- Develop early grammar awareness through usage
""")

st.header("Curriculum Structure")

st.markdown("""
1. Listening and Speaking  
2. Reading and Writing  
""")

with st.expander("Theme 1: Listening and Speaking", expanded=True):
    st.markdown("""
    ## Units

    ### Unit 1: Introduction to Oral Communication
    - Self introduction
    - My family
    - My school
    - My friends
    - My favourite things

    ### Unit 2: Everyday Conversation Skills
    - Home
    - Classroom
    - Playground
    - Market
    - Festivals
    - Greetings
    - Asking and answering questions

    ### Unit 3: Listening Skills
    - Listen carefully
    - Follow instructions
    - Understand short conversations
    - Respond correctly

    ### Unit 4: Poems and Rhymes
    - Recitation
    - Rhythm
    - Pronunciation
    - Expression
    - Voice modulation
    - Action-based poems

    ### Unit 5: Story Listening and Storytelling
    - Moral stories
    - Traditional stories
    - Animal stories
    - Family stories
    - Fantasy stories
    - Retelling in sequence
    - Changing endings

    ### Unit 6: Picture Talk and Vocabulary
    - Speaking from pictures
    - Giving titles
    - Riddles
    - Rhyming words
    - Word chain
    - Antakshari
    """)

with st.expander("Theme 2: Reading and Writing"):
    st.markdown("""
    ## Units

    ### Unit 7: Reading Readiness
    - Picture reading
    - Reading posters
    - Reading advertisements
    - Reading labels
    - Reading school displays

    ### Unit 8: Reading Poems and Short Texts
    - Reading poems
    - Reading stories
    - Short dialogues
    - One-act plays
    - Reading comprehension

    ### Unit 9: Sentence Building
    - Word to sentence
    - Sentence writing
    - Sequence writing

    ### Unit 10: Picture-Based Writing
    - Picture description
    - Caption writing
    - Story from pictures

    ### Unit 11: Creative Writing
    - My family
    - My favourite game
    - My best friend
    - My school
    - Festival
    - Picnic
    - Market visit
    - Zoo visit

    ### Unit 12: Grammar Awareness
    - Naming words
    - Action words
    - Describing words
    - Pronouns
    - Opposite words

    ### Unit 13: Sound and Letter Awareness
    - ड़ / ढ़
    - श / स
    - द / ध
    - ग / घ
    - संयुक्त व्यंजन
    - Words with र forms
    - ऋ sound words
    """)

st.header("Suggested Yearly Flow")

st.table({
    "Month": [
        "Month 1", "Month 2", "Month 3", "Month 4", "Month 5", "Month 6",
        "Month 7", "Month 8", "Month 9", "Month 10", "Month 11", "Month 12"
    ],
    "Topics": [
        "Self Introduction & Listening",
        "Everyday Conversation",
        "Poems & Rhymes",
        "Story Listening & Storytelling",
        "Picture Talk & Vocabulary",
        "Reading Readiness",
        "Poems & Story Reading",
        "Sentence Writing",
        "Picture-Based Writing",
        "Creative Writing",
        "Grammar Awareness",
        "Revision & Integrated Activities"
    ]
})

st.header("Suggested Project Ideas")

st.markdown("""
1. My Family Book  
2. Picture Story Book  
3. Festival Description  
4. Favourite Poem Recitation  
5. Riddle Collection Notebook  
6. Vocabulary Scrapbook  
7. My Favourite Season Poster  
8. Draw and Describe Activity  
""")