import heapq     #used for priority queues
from collections import defaultdict, deque  #defaultdict created empty lists automatically
from typing import List, Dict, Tuple  #helps to identify what type of data are expect
import random #to generate random numbers
import math   #for mathematical operations

class Song:     #creates a class named songs to store songs with their attributes

    def __init__(self, song_id: str, title: str, artist: str, genre: str,
                 tempo: float, energy: float, danceability: float, popularity: int):
        self.song_id = song_id    # Time:0(1) Space: 0(1) unique id for each songs     
        self.title = title        #Time:0(1) Space: 0(1) name of the song
        self.artist = artist      # Time: 0(1) Space: 0(1) name of artist of the song
        self.genre = genre        # Time: 0(1) Space: 0(1) genre of the song - Pop, Hip Hop, Rock, Classic etc
        self.tempo = tempo        # Time: 0(1) Space: 0(1)beats per minute
        self.energy = energy      # Time:0(1) Space: 0(1) how energitic the song is - (0-1)  -0.5-medium energy, 1.0-high energy
        self.danceability = danceability  # Time: 0(1) Space: 0(1) how the songs is good for dancing (0-1)- 0.8-very dancable, 0.2-not dancable
        self.popularity = popularity  # Time: 0(1) Space: 0(1) how popular the song is (0-100) - 90-very popular, 20-not very popular

class User: #creates a class named User 

    def __init__(self, user_id: str):
        self.user_id = user_id # Time:0(1) Space:0(1) store user name
        self.liked_songs = []  # Time:0(10 Space: 0(1)array to store user's preferred songs IDs
        self.listening_history = deque(maxlen=50)  #  Time:0(1) Space: 0(1) last 50 songs that were listened by user and old songs remove automatically
        self.preferences = {}  #  Time: 0(1) Space: 0(1) Genre preferences of the user

class MusicRecommendationEngine:  #create a class named MusicRecommendationEngine


    def __init__(self):
        # Hash maps for O(1) lookup
        self.songs = {}  #  Time:0(1) Space: 0(1) song id as the key and song object as value
        self.users = {}  #  Time:0(1) Space: 0(1)user id as the key and user object as value
        self.genre_songs = defaultdict(list)  # Time:0(1) Space: 0(1) songs are grouped by its genre
        self.artist_songs = defaultdict(list)  #  Time: 0(1) Space: 0(1) songs are grouped by artists
