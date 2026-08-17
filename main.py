import pygame
import time

pygame.init()
pygame.mixer.init()

pygame.mixer.music.load("music/demo_song.mp3")
pygame.mixer.music.play()

print("Music Started Playing...")

while pygame.mixer.music.get_busy():
    time.sleep(5)
    print("Music is Playing...")

print("Music Ended")

pygame.quit()