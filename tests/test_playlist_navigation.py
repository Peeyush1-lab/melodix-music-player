from src.melodix.song import Song
from src.melodix.playlist import Playlist


song1 = Song(
    "Song 1",
    "Artist 1",
    "Album 1",
    "music/demo_song.mp3"
)

song2 = Song(
    "Song 2",
    "Artist 2",
    "Album 2",
    "music/demo_song.mp3"
)

song3 = Song(
    "Song 3",
    "Artist 3",
    "Album 3",
    "music/demo_song.mp3"
)

playlist = Playlist("Navigation Test")

playlist.add_song(song1)
playlist.add_song(song2)
playlist.add_song(song3)

print("Current:", playlist.current_song().title)

playlist.next_song()
print("Next:", playlist.current_song().title)

playlist.next_song()
print("Next:", playlist.current_song().title)

playlist.previous_song()
print("Previous:", playlist.current_song().title)