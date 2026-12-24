# Playlist Manager

# Requirements

# 1. Add a new song to the playlist.
# 2. Remove a song entered by the user.
# 3. Move a song to a different position using list operations.
# 4. Display the first 3 songs.
# 5. Display the last 3 songs.
# 6. Display the playlist in reverse order.
# 7. Check whether a particular song exists in the playlist.
# 8. Display the total number of songs.

# Restrictions

# - Use append(), insert(), remove() and pop().
# - Use indexing and slicing.
# - Don't use any external library.

songs = [
    "Song A", "Song B", "Song C",
    "Song D", "Song E", "Song F"
]

songs.append("Song G")
product = input("Enter the Song to Remove").strip().title()
if product in songs:
    songs.remove(product)
else:
    print("Song not found")

song = input("Enter song to move: ").strip().title()

if song in songs:
    old_index = songs.index(song)
    removed_song = songs.pop(old_index)

    new_index = int(input("Enter new position: "))

    if 0 <= new_index <= len(songs):
        songs.insert(new_index, removed_song)
    else:
        print("Invalid position!")
        songs.insert(old_index, removed_song)
else:
    print("Song not found!")
    
print(songs)
print(songs[:3])
print(songs[-3:])
print(songs[::-1])

print("Song B"in songs)
print(len(songs))
