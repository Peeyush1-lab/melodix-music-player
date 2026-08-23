from src.melodix.song import Song


song = Song(
    title="Demo Song",
    artist="Unknown Artist",
    album="Demo Album",
    file_path="music/demo_song.mp3"
)

print("Title:", song.title)
print("Artist:", song.artist)
print("Album:", song.album)
print("File:", song.file_path)