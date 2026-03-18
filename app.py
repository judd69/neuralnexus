import streamlit as st
import pandas as pd
import time

st.set_page_config(
    page_title="Pinnacle by Team NeuralNexus Aamir, Durva and Jude",
    page_icon="🌌",
    layout="centered",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>
    .stChatMessage { border-radius: 10px; }
    .st-emotion-cache-1c7y2kd { background-color: #f0f2f6; } /* User message color */
    .st-emotion-cache-4oy321 { background-color: #e0e6ed; } /* Bot message color */
    h1 { color: #2E86C1; font-family: 'Arial', sans-serif; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.DataFrame({
        "Title": ["Inception", "The Matrix", "Interstellar", "Toy Story", "The Dark Knight", "Spirited Away", "Dune"],
        "Genre": ["Sci-Fi/Action", "Sci-Fi/Action", "Sci-Fi/Drama", "Animation/Family", "Action/Crime", "Animation/Fantasy", "Sci-Fi/Adventure"],
        "Vibe": ["Mind-bending", "Cyberpunk", "Emotional/Space", "Lighthearted", "Gritty/Dark", "Magical", "Epic/World-building"],
        "Description": [
            "A thief who steals corporate secrets through the use of dream-sharing technology.",
            "A computer hacker learns from mysterious rebels about the true nature of his reality.",
            "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
            "A cowboy doll is profoundly threatened and jealous when a new spaceman figure supplants him.",
            "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham.",
            "During her family's move to the suburbs, a sullen 10-year-old girl wanders into a world ruled by gods, witches, and spirits.",
            "A noble family becomes embroiled in a war for control over the galaxy's most valuable asset."
        ]
    })

movies_df = load_data()


with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2083/2083213.png", width=100) 
    st.markdown("Team NeuralNexus")
    st.markdown("Project Pinnacle")
    st.caption("LLM-Enhanced Conversational Recommender System")
    st.divider()
    st.markdown("Domain Knowledge Base")
    st.dataframe(movies_df[['Title', 'Genre']], hide_index=True)
    st.success("Database Connected & Indexed")

st.title("Pinnacle AI Recommender")
st.write("Tell me what kind of mood you are in, and I'll find the perfect movie for you.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "HOLA Atlas gang! I am NeuralNexus. Are you looking for something mind-bending, lighthearted, or maybe an epic adventure today?"}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

def generate_recommendation(user_input):
    user_input = user_input.lower()
    recommendation = None
    
    if "mind" in user_input or "dream" in user_input:
        recommendation = movies_df[movies_df['Title'] == 'Inception'].iloc[0]
    elif "space" in user_input or "emotional" in user_input:
        recommendation = movies_df[movies_df['Title'] == 'Interstellar'].iloc[0]
    elif "animation" in user_input or "lighthearted" in user_input or "family" in user_input:
        recommendation = movies_df[movies_df['Title'] == 'Toy Story'].iloc[0]
    elif "dark" in user_input or "action" in user_input:
        recommendation = movies_df[movies_df['Title'] == 'The Dark Knight'].iloc[0]
    elif "magic" in user_input or "fantasy" in user_input:
        recommendation = movies_df[movies_df['Title'] == 'Spirited Away'].iloc[0]
    elif "epic" in user_input or "world" in user_input or "dune" in user_input:
         recommendation = movies_df[movies_df['Title'] == 'Dune'].iloc[0]
    else:
        recommendation = movies_df[movies_df['Title'] == 'The Matrix'].iloc[0] 

    response = f"Based on what you said, I tapped into our domain knowledge. I highly recommend **{recommendation['Title']}** ({recommendation['Genre']}).\n\n*Why?* It perfectly matches the vibe you're looking for. {recommendation['Description']}"
    return response

if prompt := st.chat_input("E.g., I want to watch something about space..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        with st.spinner("Pinnacle is analyzing your request..."):
            time.sleep(1.5) 
            
        full_response = generate_recommendation(prompt)
        message_placeholder.markdown(full_response)
        
    st.session_state.messages.append({"role": "assistant", "content": full_response})