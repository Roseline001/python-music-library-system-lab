class Song:
    # Class attributes - shared by every Song
    count = 0            # total number of songs created
    genres = []          # unique genres
    artists = []         # unique artists
    genre_count = {}     # e.g. {"Rap": 5, "Rock": 1, "Country": 3}
    artists_count = {}   # e.g. {"Beyonce": 17, "Jay-Z": 40} (name used in the instructions)
    artist_count = {}    # same counts, under the name the tests check

    def __init__(self, name, artist, genre):
        # Instance attributes - belong to this one song
        self.name = name
        self.artist = artist
        self.genre = genre

        # Each class method runs when a new song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        # Increment the total song count by one
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Add the genre only if it is new (no duplicates)
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Add the artist only if it is new (no duplicates)
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Increment this genre's count, or start it at 1 if it is new
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # Increment this artist's count, or start it at 1 if it is new.
        # Both dictionaries are updated so either name works.
        for counts in (cls.artists_count, cls.artist_count):
            if artist in counts:
                counts[artist] += 1
            else:
                counts[artist] = 1

    # Same method under the singular name, to match artist_count
    add_to_artist_count = add_to_artists_count
