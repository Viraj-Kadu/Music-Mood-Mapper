import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

# Step 1: Load environment variables from .env
load_dotenv()

# Step 2: Get credentials from environment
client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

# Step 3: Setup authentication manager
auth_manager = SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
)

# Step 4: Create Spotify client
sp = spotipy.Spotify(auth_manager=auth_manager)

# Step 5: Search for an artist
results = sp.search(q="Pink Floyd", type="track", limit=5)

# Step 6: Extract and print useful info
tracks = results['tracks']['items']
tracks_data = []
for track in tracks:
    name = track['name']
    artist = track['artists'][0]['name']
    print(track)
    print(f"Track: {name} | Artist: {artist}")