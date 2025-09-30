import heapq     #used for priority queues
from collections import defaultdict, deque  #defaultdict created empty lists automatically
from typing import List, Dict, Tuple  #helps to identify what type of data are expect
import random #to generate random numbers
import math   #for mathematical operations

class Song:     #creates a class named songs to store songs with their attributes

    def __init__(self, song_id: str, title: str, artist: str, genre: str,
                 tempo: float, energy: float, danceability: float, popularity: int):
        self.song_id = song_id    #unique id for each songs
        self.title = title        #name of the song
        self.artist = artist      #name of artist of the song
        self.genre = genre        #genre of the song - Pop, Hip Hop, Rock, Classic etc
        self.tempo = tempo        #beats per minute
        self.energy = energy      #how energitic the song is - (0-1)  -0.5-medium energy, 1.0-high energy
        self.danceability = danceability  #how the songs is good for dancing (0-1)- 0.8-very dancable, 0.2-not dancable
        self.popularity = popularity  # how popular the song is (0-100) - 90-very popular, 20-not very popular

class User: #creates a class named

    def __init__(self, user_id: str):
        self.user_id = user_id #store user name
        self.liked_songs = []  # array to store user's preferred songs IDs
        self.listening_history = deque(maxlen=50)  # last 50 songs that were listened by user and old songs remove automatically
        self.preferences = {}  # Genre preferences of the user

class MusicRecommendationEngine:  #create a class named MusicRecommendationEngine


    def __init__(self):
        # Hash maps for O(1) lookup
        self.songs = {}  # song id as the key and song object as value
        self.users = {}  # user id as the key and user object as value
        self.genre_songs = defaultdict(list)  # songs are grouped by its genre
        self.artist_songs = defaultdict(list)  # songs are grouped by artists

    def add_song(self, song: Song) -> None:  # define a function named add_song and this funcion adds songs to the recommendation system

        self.songs[song.song_id] = song #store a new song in main dictionary
        self.genre_songs[song.genre].append(song.song_id) # add song id to genre list in main dictionary
        self.artist_songs[song.artist].append(song.song_id)  # add song id to artist list in main dictionary

    def add_user(self, user: User) -> None:  # define a function named add_user for store new user in main function named MusicRecommendationEngine

        self.users[user.user_id] = user #store a new user in users dictionary

    def user_likes_song(self, user_id: str, song_id: str) -> None: # define a function named user_likes_songs and run when a user likes a song


        if user_id in self.users and song_id in self.songs: # check whether the relevant user and song exists
            user = self.users[user_id] #get user object
            song = self.songs[song_id] # get song object


            user.liked_songs.append(song_id) # adds song to user's linked list
            user.listening_history.append(song_id) #adds users listening history

            # Update genre preferences
            genre = song.genre
            if genre in user.preferences:
                user.preferences[genre] += 1 #if user already has this genre update count by 1
            else:
                user.preferences[genre] = 1 #if it is a new genre count set to 1

    def calculate_song_similarity(self, song1_id: str, song2_id: str) -> float: # define a function named calculate_song_similarity to identify how similar two songs are



        song1 = self.songs[song1_id]  #get first song
        song2 = self.songs[song2_id]  # get second song


        tempo_diff = abs(song1.tempo - song2.tempo) / 200  # how different are these songs speeds
        energy_diff = abs(song1.energy - song2.energy) # how different is their energy
        dance_diff = abs(song1.danceability - song2.danceability) # how different is their daceability

        distance = math.sqrt(tempo_diff**2 + energy_diff**2 + dance_diff**2) # calculate total distance using Pythagoras therom

        similarity = 1 / (1 + distance)  # Convert distance to similarity


        if song1.genre == song2.genre: # same genre
            similarity += 0.2
        if song1.artist == song2.artist: # same artist
            similarity += 0.1

        return min(similarity, 1.0) # similarity doesn't above 1.0

    def content_based_recommendations(self, user_id: str, num_recommendations: int = 10) -> List[str]: # define a function named content_based_recommendation to identify user's similar taste songs


        if user_id not in self.users: # check whether the user isn't exist if it true return an empty list
            return []

        user = self.users[user_id] # the user hasn't like any songs also return an empty list
        if not user.liked_songs:
            return []


        recommendations = []  # create empty list to store best recommendations

        for song_id in self.songs: # look at all songs in recommendation engine
            if song_id not in user.liked_songs:  # neglect songs which user is already like
            # find each song is how similar to user's liked songs

                total_similarity = 0  # total similarity starts with 0
                for liked_song in user.liked_songs: # go through each user's liked songs
                    total_similarity += self.calculate_song_similarity(song_id, liked_song) # add similarity score

                avg_similarity = total_similarity / len(user.liked_songs) # get average similarity


                popularity_boost = self.songs[song_id].popularity / 1000 # add small bons for popular songs
                final_score = avg_similarity + popularity_boost # combine similarity and popularity

                if len(recommendations) < num_recommendations: # if we haven't enough recommendations yet
                    heapq.heappush(recommendations, (final_score, song_id)) # add this song to recommendations
                elif final_score > recommendations[0][0]: # if this sing is better than the worst recommendation
                    heapq.heapreplace(recommendations, (final_score, song_id)) # replace the worst recommendation with this better recommendation



        result = [song_id for score, song_id in sorted(recommendations, reverse=True)] # sort recommendations from highest score to lower score
        return result # return the list of recommended songs IDs


    def collaborative_filtering_recommendations(self, user_id: str, num_recommendations: int = 10) -> List[str]: #define a function named collaborative_filtering_recommendation to find similar taste users and their liked songs


        if user_id not in self.users: # check whether the user id in users list and not the user id in list return an empty list
            return []

        target_user = self.users[user_id]# get user who we are making recommendations
        user_similarities = []  # List to store how similar other users are

        # Find similar users using Jaccard similarity method
        for other_user_id, other_user in self.users.items(): # look every other users
            if other_user_id != user_id and other_user.liked_songs: # neglect the user who is making this recommendation

                target_songs = set(target_user.liked_songs) # convert liked songs to a set
                other_songs = set(other_user.liked_songs) # convert other user's liked songs to a set
                 # here we use set operations
                if target_songs and other_songs:
                    intersection = len(target_songs.intersection(other_songs))# count songs both users like
                    union = len(target_songs.union(other_songs)) # count total unique songs both users have
                    jaccard_similarity = intersection / union if union > 0 else 0 #calculate similarity

                    user_similarities.append((jaccard_similarity, other_user_id))


        user_similarities.sort(reverse=True)# sort users by similarity
        top_similar_users = user_similarities[:5]  # take top five similar users


        song_scores = defaultdict(float) # dictionary for count songs recommendation score
        target_liked_songs = set(target_user.liked_songs) # songs that target users already likes

        for similarity, similar_user_id in top_similar_users:
            similar_user = self.users[similar_user_id]
            for song_id in similar_user.liked_songs:
                if song_id not in target_liked_songs:
                    song_scores[song_id] += similarity


        recommendations = []
        for song_id, score in song_scores.items():
            if len(recommendations) < num_recommendations:
                heapq.heappush(recommendations, (score, song_id))
            elif score > recommendations[0][0]:
                heapq.heapreplace(recommendations, (score, song_id))

        result = [song_id for score, song_id in sorted(recommendations, reverse=True)]
        return result

    def genre_based_recommendations(self, user_id: str, num_recommendations: int = 5) -> List[str]:# define a function named genre_based_recommendations to recommend songs by considering the most favourite genres of the user


        if user_id not in self.users:# whether the user hasn't genre preferences return an empty list
            return []

        user = self.users[user_id]
        if not user.preferences:
            return []

        recommendations = []
        user_liked_songs = set(user.liked_songs) #songs that the user already likes


        top_genres = sorted(user.preferences.items(), key=lambda x: x[1], reverse=True)[:2] # sort genres considering how many songs user like in each genre
        # take top two genres of the user

        for genre, preference_count in top_genres:
            genre_songs = self.genre_songs[genre] # get all songs in this genre

            # create a list of songs user hasn't like considering popularsity
            genre_song_objects = [(self.songs[song_id].popularity, song_id)
                                for song_id in genre_songs
                                if song_id not in user_liked_songs]

            genre_song_objects.sort(reverse=True) # sort songs by popularsity

            # Add top songs from this genre
            for _, song_id in genre_song_objects[:num_recommendations//2]: # take half of recommendations from the genre
                if len(recommendations) < num_recommendations:
                    recommendations.append(song_id)

        return recommendations # create a recommendations list

    def get_hybrid_recommendations(self, user_id: str, num_recommendations: int = 20) -> List[str]:# define a function named get_hybrid_recommendations to combine all above three recommendation methods


        content_based = self.content_based_recommendations(user_id, num_recommendations//2) # get content-based recommendations
        collab_based = self.collaborative_filtering_recommendations(user_id, num_recommendations//3)# get collaborative filtering recommendations
        genre_based = self.genre_based_recommendations(user_id, num_recommendations//4) # get genre based recommendations



        seen = set() # keep songs we have already added
        final_recommendations = [] # final list to return

        # first content-based, second- collaborative filtering and third genre based recommendations
        for rec_list in [content_based, collab_based, genre_based]:
            for song_id in rec_list:
                if song_id not in seen and len(final_recommendations) < num_recommendations: # to prevent adding same song twice
                    final_recommendations.append(song_id)
                    seen.add(song_id) # remember we already added this song

        return final_recommendations # return final recommendation list


    def display_user_profile(self, user_id: str): # define a function named display_user_profile to print information about users


        if user_id not in self.users: # check whether the user is exists in the system
            print(f"User {user_id} not found!")
            return

        user = self.users[user_id]
        print(f"\n=== User Profile: {user_id} ===")
        print(f"Liked Songs ({len(user.liked_songs)}):")
        for song_id in user.liked_songs:
            song = self.songs[song_id]
            print(f"  - {song.title} by {song.artist} ({song.genre})")# print user likes songs with title , atrist and genre

        print(f"\nGenre Preferences:")
        for genre, count in sorted(user.preferences.items(), key=lambda x: x[1], reverse=True):
            print(f"  - {genre}: {count} songs") # print most like genre first


def system_demo(): # define a function named system_demo to test the above code with sample data



    print("Music recommendation engine demonstration\n")

    # initialize the system
    engine = MusicRecommendationEngine()

    # make sample data sets
    songs_data = [
        ("s1", "Blinding Lights", "The Weeknd", "Pop", 171, 0.73, 0.51, 88),
        ("s2", "Shake It off", "Tylor Swift", "Pop", 95, 0.82, 0.54, 85),
        ("s3", "Levitating", "Dua Lipa", "Pop", 103, 0.82, 0.70, 82),
        ("s4", "Counting Stars", "OneRepublic", "Pop Rock", 178, 0.67, 0.56, 90),
        ("s5", "Sorry", "Justin Beiber", "Pop", 169, 0.76, 0.59, 87),
        ("s6", "Sicko Mode", "Travis Scott", "Hip Hop", 150, 0.70, 0.73, 84),
        ("s7", "Imagine", "John Lennon", "Classic", 80, 0.76, 0.76, 89),
        ("s8", "Roar", "Katy Perry", "Pop", 173, 0.68, 0.70, 91),
        ("s9", "Hotel Califonia", "Eagles", "Classic", 99, 0.51, 0.84, 86),
        ("s10", "Uptwon Funk", "Mark Ronson ft. Bruno Mars", "Pop", 97, 0.65, 0.51, 93),
        ("s11", "Anti-Hero", "Tylor Swift", "Pop", 134, 0.71, 0.63, 89),
        ("s12", "As It Was", "Harry Styles", "Pop", 173, 0.68, 0.70, 91),
        ("s13", "Shallow", "Lady Gaga & Bradley Cooper", "Pop", 123, 0.69, 0.81, 85),
        ("s14", "Bohemian Rhapsody", "Queen", "Classic", 125, 0.54, 0.45, 78),
        ("s15", "HUMBLE", "Kendrick Lamar", "Hip Hop", 90, 0.76, 0.76, 83),
    ]

    for song_data in songs_data: # start a loop that interate through the above songs_data list
        song = Song(*song_data)# create a new song object from data in the tuple
        engine.add_song(song)#  adds newly created songs to recommendation engine

    print(f"Added {len(songs_data)} songs to the system\n") # print how many songs were added

    # here i added four sample users
    users = ["Amali", "Charika", "Nadun", "Vethmi"] # create a list of sample user names
    for user_name in users: # loop through each user name in the list
        user = User(user_name.lower()) # create new user object with lowercase names
        engine.add_user(user) # add created user object to the engine

    #here is the music recommendation part based on various approaches for each users

    # Amali likes pop music
    print("Set user preferences")
    amali_likes = ["s1", "s2", "s3", "s10", "s11"]  # create list of song IDs that Amali likes
    for song_id in amali_likes:  # loop through each song ids in amali_likes list
        engine.user_likes_song("amali", song_id) # system register amali prefered songs

    # Charika likes classical music
    charika_likes = ["s7", "s9", "s14"]  # create list of song IDs that Charika likes
    for song_id in charika_likes: # loop through each song ids in charika_likes list
        engine.user_likes_song("charika", song_id)# system register charika prefered songs

    # Nadun likes hip hop and pop rock music
    nadun_likes = ["s6", "s4", "s15"]  # create list of song IDs that Nadun likes
    for song_id in nadun_likes: # loop through each song ids in nadun_likes list
        engine.user_likes_song("nadun", song_id)# system register nadun prefered songs

    # Vethmi has mixed taste and some are similar with Amali
    vethmi_likes = ["s1", "s8", "s13", "s7"]  # create list of song IDs that Vethmi likes
    for song_id in vethmi_likes: # loop through each song ids in vethmi_likes list
        engine.user_likes_song("diana", song_id) # system register vethmi prefered songs

     # display each user profile
    for user_id in ["amali", "charika", "nadun", "vethmi"]:
        engine.display_user_profile(user_id)

    print("\n" )
    print("Generating Recommendations")


    # Generate recommendations for Amali
    print(f"\n Hybrid Recommendations for Amali:")


    amali_recommendations = engine.get_hybrid_recommendations("amali", 8)# get hybrid recommendations for user Amali

    if amali_recommendations: # check whether any recommendation is return
        for i, song_id in enumerate(amali_recommendations, 1): # loop through each recommended songs
            song = engine.songs[song_id] # retrive song object
            print(f"{i:2d}. {song.title}") # print song number and title
            print(f"     Artist: {song.artist}") # print artist name
            print(f"     Genre: {song.genre}") # print genre
            print(f"     Popularity: {song.popularity}/100") # print popularity score
            print(f"     Features: Tempo={song.tempo}, Energy={song.energy:.2f}, Dance={song.danceability:.2f}") # print beat per minute, dancability and energy of the song

            print() # print a blank line

    else: # if recommendations not found
        print("No recommendations available") # print 'No recommendations available'

    # How different recommendation types work on Amali
    print(f"\n How different recommendation types suggest songs for Amali:")


    content_based = engine.content_based_recommendations("amali", 5)#get five content-based recommendations for Amali
    print(f"Content-Based Recommendations ({len(content_based)}):")# count of content-based recommendations
    for song_id in content_based:# loop through each recommended song
        song = engine.songs[song_id] # get song object
        print(f"  • {song.title} - {song.artist} ({song.genre})") # print song title,artist and genre

    collab_based = engine.collaborative_filtering_recommendations("amali", 5)# get five collaborative filter based recommendations for Amali

    print(f"\nCollaborative Filtering Recommendations ({len(collab_based)}):")# count of collaborative-fliter recommendations
    for song_id in collab_based:# loop through each recommended song
        song = engine.songs[song_id] # get song object
        print(f"  • {song.title} - {song.artist} ({song.genre})")# print song title, artist and genre

    genre_based = engine.genre_based_recommendations("amali", 5)# get five genre based recommendations
    print(f"\nGenre-Based Recommendations ({len(genre_based)}):")#count of genre based recommendations
    for song_id in genre_based:# loop through each recommended song
        song = engine.songs[song_id]# get song object
        print(f"  • {song.title} - {song.artist} ({song.genre})")# print song title,artist and genre

    # Test the above code with other users
    print(f"\n Recommendations for Charika:")
    print("\n" )
    charika_recs = engine.get_hybrid_recommendations("charika", 5)# get five recommendations for charika
    for i, song_id in enumerate(charika_recs, 1):#loop through each recommended song

        song = engine.songs[song_id]# get song object
        print(f"{i}. {song.title} - {song.artist} ({song.genre})") # print song title, artist and genre

    print(f"\nRecommendations for Nadun:")
    print("\n" )
    nadun_recs = engine.get_hybrid_recommendations("nadun", 5)#get five recommendations for nadun
    for i, song_id in enumerate(nadun_recs, 1):# loop through each recommended song
        song = engine.songs[song_id]# get song object
        print(f"{i}. {song.title} - {song.artist} ({song.genre}") # print song title, artist and genre

    # How do similarity calculation
    print(f"\n Song similarity calculation:")

    similarity = engine.calculate_song_similarity("s1", "s2")# calculate similarity between song s1 and s2
    song1 = engine.songs["s1"] # get song object for song 1
    song2 = engine.songs["s2"]# get song object for song 2
    print(f"Similarity between '{song1.title}' and '{song2.title}': {similarity:.3f}")#print smilarity score between song 1 and song 2 and rounded to 3 decimal places


    similarity2 = engine.calculate_song_similarity("s1", "s6")  # calculate similarity score between song 1 and song 6
    song3 = engine.songs["s6"] # get song object for song 6
    print(f"Similarity between '{song1.title}' and '{song3.title}': {similarity2:.3f}")#print similarity score between song 1 and song 3 and rounded into 3 decimal places


    print(f"\n System data:")

    print(f"Total Songs: {len(engine.songs)}")#print total no of songs in the system
    print(f"Total Users: {len(engine.users)}")# print total no of users in the system
    print(f"Genres Available: {len(engine.genre_songs)}")#print total no of different genres in the system
    print(f"Artists: {len(engine.artist_songs)}")#print total no of artists in the system

    genre_counts = {genre: len(songs) for genre, songs in engine.genre_songs.items()}#create a dictionary to store genre and no of song in each genre


    print(f"\nSongs in each genre:")

    for genre, count in sorted(genre_counts.items(), key=lambda x: x[1], reverse=True):#loop through genre and sort countof songs in descending order

        print(f"  {genre}: {count} songs")#print genre and no of songs in each genre

def performance_calculation():

    print("\n" )
    print("Test performance of each operations")
    print("\n")

    import time # import time module to measure excecution time

    engine = MusicRecommendationEngine()# create a instance for MusicRecommendationEngine


    print("To test the system add at least 50 songs to the system")
    start_time = time.time() # before adding songs to the system store current time

    for i in range(50): #loop through 50 times to add songs
        song = Song(        #create new song object with test data
            f"test_song_{i}",
            f"Test Song {i}",
            f"Artist {i%50}",
            f"Genre {i%10}",
            80 + (i % 120),
            (i % 100) / 100,
            (i % 100) / 100,
            i % 100
        )
        engine.add_song(song) # add the added song to the engine

    add_time = time.time() - start_time # calculate time taken to add all songs to the system
    print(f"Time to add 50 songs: {add_time:.4f} seconds")# print how time take to add 50 songs to the system and rounded to 4


    # add a user and identify likes
    test_user = User("test_user") # add test user
    engine.add_user(test_user) # add test user to the system

    # Assume user like 30 randon songs
    start_time = time.time() # record current time before start to process
    for i in range(0, 30):#loop through 30 times
        engine.user_likes_song("test_user", f"test_song_{i}")
    like_time = time.time() - start_time # calculate time taken for whole process
    print(f"Time to process 50 likes: {like_time:.4f} seconds")# print whole time taken to process and round into 4

    # test time taken to generate recommendations
    start_time = time.time()#store current time before generate recommendations
    recommendations = engine.get_hybrid_recommendations("test_user", 20)#generate 20 recommendations for test user
    rec_time = time.time() - start_time #calculate time taken to generate recommendations
    print(f"Time to generate 20 recommendations: {rec_time:.4f} seconds")#print time taken to generate 20 recommendations
    print(f"Generated {len(recommendations)} recommendations")#print no of generated recommendations

if __name__ == "__main__":
    system_demo()
    performance_calculation()


print("End of the demo")
