from src.melodix.song import Song
from src.melodix.playlist import Playlist


song1 = Song(
    title="Demo Song 1",
    artist="Unknown Artist",
    album="Demo Album",
    file_path="music/demo_song.mp3"
)

song2 = Song(
    title="Demo Song 2",
    artist="Unknown Artist",
    album="Demo Album",
    file_path="music/demo_song.mp3"
)

playlist = Playlist("My Playlist")

playlist.add_song(song1)
playlist.add_song(song2)

print("Playlist:", playlist.name)
print("Total Songs:", playlist.size())

for song in playlist.songs:
    print(song.title)