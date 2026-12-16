class Song:
    # Class attributes - shared by every Song
    count = 0            # total number of songs created
    genres = []          # unique genres
    artists = []         # unique artists
    genre_count = {}     # e.g. {"Rap": 5, "Rock": 1}
    artist_count = {}    # e.g. {"Beyonce": 17, "Jay-Z": 40}

    def __init__(self, name, artist, genre):
        # Instance attributes - belong to this one song
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the class attributes each time a new song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artist_count(artist)

    @classmethod
    def add_song_to_count(cls):
        # Increase the total song count by one
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Add the genre only if it is not already in the list (no duplicates)
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Add the artist only if it is not already in the list (no duplicates)
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Add 1 to this genre's count, starting at 1 if it is new
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artist_count(cls, artist):
        # Add 1 to this artist's count, starting at 1 if it is new
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1

    # Same method under the name used in the lab instructions
    add_to_artists_count = add_to_artist_count
