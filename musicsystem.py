import streamlit as st
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler
import difflib
from pytube import Search  # For YouTube search

# Set Streamlit page configuration
st.set_page_config(
    page_title="Music Recommendation System",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded",
)

@st.cache_data
def load_and_preprocess_data():
    try:
        data = pd.read_csv("Hindi_Songs.csv")
    except FileNotFoundError:
        st.error("Dataset file not found. Please ensure 'Hindi_Songs.csv' is in the directory.")
        st.stop()
    
    # Drop non-numeric duration values
    data = data[pd.to_numeric(data['duration_ms'], errors='coerce').notna()]
    
    # Numerical features
    numerical_features = [
        'acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness',
        'loudness', 'speechiness', 'tempo', 'valence'
    ]
    
    # One-hot encode categorical features
    categorical_features = ['key']
    data = pd.get_dummies(data, columns=categorical_features, drop_first=True)
    
    # Scale numerical features
    scaler = StandardScaler()
    data[numerical_features] = scaler.fit_transform(data[numerical_features])
    
    # Cosine similarity matrix
    similarity_matrix = cosine_similarity(data[numerical_features])
    
    return data, similarity_matrix

data, similarity_matrix = load_and_preprocess_data()

# App title
st.title("🎵 Music Recommendation System")

# Sidebar
st.sidebar.header("🔍 Search Song")
song_name = st.sidebar.text_input("Enter Track Name:")
num_recommendations = st.sidebar.slider("Number of Recommendations", 1, 20, 10)

def find_matching_tracks(song_name, data):
    if not song_name.strip():
        return pd.DataFrame()
    # Exact match
    exact_matches = data[data["song_name"].str.lower() == song_name.lower()]
    if not exact_matches.empty:
        return exact_matches
    # Fuzzy match
    close_matches = difflib.get_close_matches(song_name.lower(), data["song_name"].str.lower(), n=5, cutoff=0.6)
    if close_matches:
        return data[data["song_name"].str.lower().isin(close_matches)]
    return pd.DataFrame()

def recommend_tracks(song_name, num_recommendations, data, similarity_matrix):
    matching_tracks = find_matching_tracks(song_name, data)
    if matching_tracks.empty:
        st.error(f"No song found for '{song_name}'. Try another name!")
        return None
    
    # If multiple matches, let user choose
    if len(matching_tracks) > 1:
        selected_song = st.selectbox("Multiple matches found. Choose one:", matching_tracks["song_name"].tolist())
        matching_tracks = matching_tracks[matching_tracks["song_name"] == selected_song]
    
    # Average feature vector
    song_features = matching_tracks[data.columns.intersection([
        'acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness',
        'loudness', 'speechiness', 'tempo', 'valence'
    ])].mean().values.reshape(1, -1)
    
    # Compute similarity
    similarity_scores = cosine_similarity(song_features, data[data.columns.intersection([
        'acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness',
        'loudness', 'speechiness', 'tempo', 'valence'
    ])])[0]
    
    # Get top similar songs (exclude input)
    top_indices = similarity_scores.argsort()[::-1][1:num_recommendations + 1]
    
    return data.iloc[top_indices][["artist_name", "song_name"]]

if st.sidebar.button("🎶 Recommend"):
    with st.spinner("Finding recommendations..."):
        recommendations = recommend_tracks(song_name, num_recommendations, data, similarity_matrix)
    
    if recommendations is not None:
        st.header("🎶 Your Recommended Songs")
        col1, col2 = st.columns([2, 1])
        with col1:
            for _, row in recommendations.iterrows():
                # Card-like container for each song
                st.markdown(
                    f"""
                    <div class="song-card">
                        <h3>🎵 {row['song_name']}</h3>
                        <p>👤 By {row['artist_name']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                # Search for YouTube video for full playback
                query = f"{row['song_name']} {row['artist_name']} official music video"
                try:
                    results = Search(query).results
                    if results:
                        video_id = results[0].video_id
                        youtube_embed_url = f"https://www.youtube.com/embed/{video_id}"
                        st.components.v1.iframe(youtube_embed_url, width=560, height=315)
                        st.markdown(f"[🔗 Open on YouTube](https://www.youtube.com/watch?v={video_id})", unsafe_allow_html=True)
                    else:
                        st.markdown('<p class="no-video">No video found. <a href="https://www.youtube.com" target="_blank">Search manually</a></p>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Error loading video: {str(e)}. Try refreshing.")

# Custom CSS with Subtle Background Image
st.markdown(
    """
   <style>
/* ------------------------------
   GLOBAL MUSIC UI THEME
--------------------------------*/
body {
    background: linear-gradient(rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0.7)),
                url('https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?auto=format&fit=crop&w=2070&q=80')
                no-repeat center center fixed;
    background-size: cover;
    color: #dff6ff;
    font-family: "Poppins", Arial, sans-serif;
}

/* ------------------------------
   MAIN TITLES
--------------------------------*/
.stTitle {
    color: #76e4ff;
    text-align: center;
    font-size: 3em;
    text-shadow: 0 0 15px #00c8ff;
    font-weight: bold;
}

.stHeader {
    color: #93eaff;
    font-size: 1.9em;
    text-shadow: 0 0 10px #00bbff;
}

/* ------------------------------
   SIDEBAR
--------------------------------*/
.stSidebar {
    background-color: rgba(15, 25, 35, 0.94);
    padding: 25px;
    border-right: 3px solid #00c3ff;
    box-shadow: 3px 0 15px rgba(0, 195, 255, 0.6);
}

/* Sidebar text */
.stSidebar, .stSidebar * {
    color: #dff6ff !important;
}

/* ------------------------------
   BUTTONS
--------------------------------*/
.stButton button {
    background: linear-gradient(135deg, #00c3ff, #0095ff);
    color: #ffffff;
    border: none;
    box-shadow: 0 0 12px #00c8ff;
    border-radius: 10px;
    padding: 14px 25px;
    font-size: 1.1em;
    transition: 0.3s ease;
}

.stButton button:hover {
    background: #5ed8ff;
    color: #000;
    box-shadow: 0 0 18px #89e7ff;
}

/* ------------------------------
   SONG CARD
--------------------------------*/
.song-card {
    background: rgba(0, 15, 25, 0.85);
    border: 2px solid #00c8ff;
    border-radius: 15px;
    padding: 22px;
    margin: 20px 0;
    box-shadow: 0 0 20px rgba(0, 195, 255, 0.4);
    transition: 0.3s ease;
}

.song-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 0 28px rgba(0, 215, 255, 0.7);
}

.song-card h3 {
    color: #82eaff;
    font-size: 1.5em;
    margin: 0 0 5px 0;
    text-shadow: 0 0 10px #00c8ff;
}

.song-card p {
    color: #bdefff;
    font-size: 1.1em;
}

/* ------------------------------
   AUDIO / IFRAME PLAYER
--------------------------------*/
iframe {
    border-radius: 12px;
    box-shadow: 0 0 15px #00c3ff;
    margin-top: 10px;
}

/* ------------------------------
   NO PREVIEW TEXT
--------------------------------*/
.no-video {
    color: #ff6b6b;
    font-weight: bold;
}

.no-video a {
    color: #00c3ff;
    text-decoration: none;
}
.no-video a:hover {
    text-shadow: 0 0 10px #00e3ff;
}
</style>


    """,
    unsafe_allow_html=True
)