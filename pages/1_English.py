import streamlit as st

st.set_page_config(page_title="Class 2 English", page_icon="📘", layout="wide")

st.title("📘 Class 2 English – Comprehensive Topic Coverage Plan")

st.markdown("""
## Goal

The aim of Class 2 English is to help children:

- Develop confidence in **listening and speaking**
- Build **reading fluency and comprehension**
- Improve **writing skills**
- Learn **grammar naturally in context**
- Expand **vocabulary and sentence formation**
- Build confidence in communication and expression
""")

st.header("Curriculum Structure")

st.markdown("""
1. Listening and Speaking  
2. Reading and Writing  
3. Grammar and Vocabulary in Context  
""")

with st.expander("Theme 1: Listening and Speaking", expanded=True):
    st.markdown("""
    ## Units

    ### Unit 1: Everyday Conversation Skills
    - Introducing self
    - Talking about family
    - Talking about school, classroom, neighbourhood, park and friends

    ### Unit 2: Role Play and Conversation
    - Buying things from a shop
    - Talking to a teacher
    - Visiting a doctor
    - Greeting people
    - Telephone conversation
    - Meeting a friend

    ### Unit 3: Storytelling and Narration
    - Moral stories
    - Folk tales
    - Animal stories
    - Family stories
    - Fantasy stories
    - Beginning, middle and ending

    ### Unit 4: Listening Comprehension
    - Poems
    - Stories
    - Instructions
    - Classroom conversations
    - Who, What, Where, When, Why questions

    ### Unit 5: Poetry Recitation
    - Pronunciation
    - Rhythm
    - Expression
    - Voice modulation
    - Actions

    ### Unit 6: Vocabulary Through Speaking
    - Home
    - School
    - Food
    - Animals
    - Seasons
    - Feelings
    - Actions
    """)

with st.expander("Theme 2: Reading and Writing"):
    st.markdown("""
    ## Units

    ### Unit 7: Picture Reading
    - Observe pictures
    - Answer questions
    - Describe scenes
    - Sequence pictures

    ### Unit 8: Reading Skills
    - Read aloud
    - Silent reading
    - Poems
    - Stories
    - Short passages
    - Folktales
    - Myths
    - Picture books

    ### Unit 9: Reading Comprehension
    - Characters
    - Sequence of events
    - Feelings and actions

    ### Unit 10: Dictation Skills
    - Familiar words
    - Three and four letter words
    - Simple sentences

    ### Unit 11: Sentence Writing
    Suggested topics:
    - My Family
    - My School
    - My Favourite Food
    - A Visit to the Zoo
    - My Best Friend
    - My Pet
    - My Favourite Toy
    - My Classroom
    - Class Picnic
    - Rainy Day

    ### Unit 12: Writing from Experience
    - Daily routine
    - Family celebrations
    - School events
    - Trips and visits
    """)

with st.expander("Theme 3: Grammar and Vocabulary in Context"):
    st.markdown("""
    ## Units

    ### Unit 13: Nouns
    - Common nouns
    - Proper nouns
    - Countable nouns
    - Uncountable nouns

    ### Unit 14: Verbs
    - Run
    - Jump
    - Eat
    - Play
    - Read

    ### Unit 15: Adjectives
    - Big
    - Small
    - Tall
    - Happy
    - Beautiful

    ### Unit 16: Conjunctions
    - And
    - But

    ### Unit 17: Prepositions
    - In
    - On
    - Under
    - Behind
    - Near
    - Between

    ### Unit 18: Pronouns
    - Myself
    - Ourselves
    - Himself
    - Herself

    ### Unit 19: Punctuation
    - Capital letters
    - Full stop
    - Comma
    - Question mark

    ### Unit 20: Vocabulary Development
    - Synonyms
    - Antonyms
    - Homophones
    - Meaning through context
    """)

st.header("Suggested Yearly Flow")

st.table({
    "Month": [
        "Month 1", "Month 2", "Month 3", "Month 4", "Month 5", "Month 6",
        "Month 7", "Month 8", "Month 9", "Month 10", "Month 11", "Month 12"
    ],
    "Topics": [
        "Self Introduction & Conversation",
        "Role Play & Speaking",
        "Storytelling & Listening",
        "Poetry Recitation",
        "Picture Reading",
        "Reading Skills",
        "Reading Comprehension",
        "Dictation & Sentence Writing",
        "Writing from Experience",
        "Grammar – Nouns, Verbs, Adjectives",
        "Grammar – Pronouns, Prepositions, Conjunctions",
        "Vocabulary, Revision & Speaking Practice"
    ]
})

st.header("Suggested Project Ideas")

st.markdown("""
1. My English Picture Dictionary  
2. Favourite Story Retelling  
3. Poetry Recitation Book  
4. My Family Scrapbook  
5. Story Sequencing Activity  
6. Vocabulary Wall Chart  
7. Grammar Through Pictures  
8. Class Storybook Creation  
""")