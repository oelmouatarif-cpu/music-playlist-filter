# music playlist project
# for my python class
# using functional programming stuff we learned

# i learned about map, filter, and lambda from the codecademy course

songs = [
    {"title": "Neon Dreams", "artist": "Synthwave Collective", "genre": "Synthwave", "bpm": 128, "mood": "energetic", "rating": 4.8},
    {"title": "Cafe Noir", "artist": "Jean Dubois", "genre": "Jazz", "bpm": 72, "mood": "chill", "rating": 4.5},
    {"title": "Mountain Echo", "artist": "Terra and Moss", "genre": "Folk", "bpm": 88, "mood": "chill", "rating": 4.2},
    {"title": "Bass Protocol", "artist": "DJ Nexus", "genre": "EDM", "bpm": 145, "mood": "energetic", "rating": 4.0},
    {"title": "Midnight Sax", "artist": "Clara Voss", "genre": "Jazz", "bpm": 65, "mood": "chill", "rating": 4.9},
    {"title": "Golden Horizon", "artist": "The Wanderers", "genre": "Folk", "bpm": 94, "mood": "happy", "rating": 4.6},
    {"title": "Override", "artist": "VLTG", "genre": "EDM", "bpm": 150, "mood": "energetic", "rating": 4.1},
    {"title": "Still Waters", "artist": "Aimee Ray", "genre": "Folk", "bpm": 76, "mood": "chill", "rating": 4.7},
    {"title": "City Lights", "artist": "Synthwave Collective", "genre": "Synthwave", "bpm": 120, "mood": "happy", "rating": 4.3},
    {"title": "Blue Reverie", "artist": "Marcus Cole", "genre": "Jazz", "bpm": 80, "mood": "sad", "rating": 4.4},
]

# filter by genre using filter() and lambda
# i think this is right
jazz_songs = list(filter(lambda s: s["genre"] == "Jazz", songs))
print("Jazz songs:")
print(jazz_songs)

print()

# filter by mood
chill_songs = list(filter(lambda s: s["mood"] == "chill", songs))
print("Chill songs:")
print(chill_songs)

print()

# filter songs with high bpm (over 120)
fast_songs = list(filter(lambda s: s["bpm"] > 120, songs))
print("Fast songs (bpm > 120):")
print(fast_songs)

print()

# using map() to get just the titles
# map returns a map object so you need list()
all_titles = list(map(lambda s: s["title"], songs))
print("All titles:")
print(all_titles)

print()

# get titles of only the chill songs
# i chained filter and map together here
chill_titles = list(map(lambda s: s["title"], filter(lambda s: s["mood"] == "chill", songs)))
print("Chill song titles:")
print(chill_titles)

print()

# filter top rated songs (4.5 and above)
top_rated = list(filter(lambda s: s["rating"] >= 4.5, songs))
print("Top rated songs (4.5+):")
for song in top_rated:
    print(song["title"], "-", song["artist"])

print()

# use map to make all titles uppercase
# not sure if this is useful but it shows map works
upper_titles = list(map(lambda s: s["title"].upper(), songs))
print("Titles in uppercase:")
print(upper_titles)

print()

# EDM songs that are energetic
# using two filters i guess
edm_songs = list(filter(lambda s: s["genre"] == "EDM", songs))
energetic_edm = list(filter(lambda s: s["mood"] == "energetic", edm_songs))
print("Energetic EDM songs:")
for song in energetic_edm:
    print(song["title"])

print()

# get the bpms using map
all_bpms = list(map(lambda s: s["bpm"], songs))
print("All BPMs:", all_bpms)

# average bpm
# had to look up how to do average
avg_bpm = sum(all_bpms) / len(all_bpms)
print("Average BPM:", avg_bpm)
