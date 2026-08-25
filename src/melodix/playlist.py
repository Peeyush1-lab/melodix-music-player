class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
        self.current_index = 0

    def add_song(self, song):
        self.songs.append(song)

    def remove_song(self, song):
        self.songs.remove(song)

    def size(self):
        return len(self.songs)

    def current_song(self):
        if not self.songs:
            return None

        return self.songs[self.current_index]

    def next_song(self):
        if not self.songs:
            return None

        if self.current_index < len(self.songs) - 1:
            self.current_index += 1

        return self.songs[self.current_index]

    def previous_song(self):
        if not self.songs:
            return None

        if self.current_index > 0:
            self.current_index -= 1

        return self.songs[self.current_index]

    def get_current_title(self):
        song = self.current_song()
        return song.title if song else "No song"