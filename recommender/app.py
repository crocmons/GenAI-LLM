import pickle
import streamlit as st
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

CLIENT_ID = "dd91c7e27044473985431b8a8e3893df"
CLIENT_SECRET = "8fc15ea117594b52884b345fd421dff1"

# Initialize the spotify client
client_credentials_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)

sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

def get_song_album_cover_url(song_name, artist_name):
    search_query = f"track:{song_name} artist:{artist_name}"
    results = sp.search(q=search_query, type="track")

    if results and results["tracks"]["items"]:
        track = results["tracks"]["items"][0]
        album_cover_url = track["album"]["images"][0]["url"]
        print(album_cover_url)
        return album_cover_url
    else:
        return "./unknown-song.jpg"
    
def recommend(song):
    index = music[music['track_name'] == song].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x:x[1])
    recommended_songs_name = []
    recommended_songs_posters = []

    for i in distances[1:6]:
        # fetch the song name
        artist = music.iloc[i[0]].track_artist
        print(artist)
        print(music.iloc[i[0]].track_name)
        recommended_songs_posters.append(get_song_album_cover_url(music.iloc[i[0]].track_name, artist))
        recommended_songs_name.append(music.iloc[i[0]].track_name)
    return recommended_songs_name, recommended_songs_posters    







st.header("Music Recommendation System")
music = pickle.load(open('data/song_data.pkl','rb'))
similarity = pickle.load(open('data/song_similarity.pkl', 'rb'))

music_list = music['track_name'].values
selected_music = st.selectbox(
    "Type or select a music from the dropdown",
    music_list
)

if st.button("Show Recommendations"):
    recommended_songs_name, recommended_songs_posters = recommend(selected_music)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_songs_name[0])
        st.image(recommended_songs_posters[0])
    with col2:
        st.text(recommended_songs_name[1])
        st.image(recommended_songs_posters[1])
    with col3:
        st.text(recommended_songs_name[2])
        st.image(recommended_songs_posters[2])  

    with col4:
        st.text(recommended_songs_name[3])
        st.image(recommended_songs_posters[3])      
    with col5:
        st.text(recommended_songs_name[4])
        st.image(recommended_songs_posters[4])    
    
