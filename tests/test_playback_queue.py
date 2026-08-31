from src.melodix.song import Song
from src.melodix.playback_queue import PlaybackQueue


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


queue = PlaybackQueue()

queue.enqueue(song1)
queue.enqueue(song2)
queue.enqueue(song3)

print("Queue Size:", queue.size())

next_song = queue.peek()

if next_song:
    print("Next Song:", next_song.title)

played_song = queue.dequeue()

if played_song:
    print("Removed:", played_song.title)

next_song = queue.peek()

if next_song:
    print("New Next Song:", next_song.title)

print("Queue Size:", queue.size())