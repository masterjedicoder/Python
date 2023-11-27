"""from pytube import YouTube
from sys import argv

link = argv[1]
yt = YouTube(link)

print("Title: ", yt.title)

print("Views: ", yt.views)

yd = yt.streams.get_highest_resolution()

yd.download('/Users/avyukt/Desktop/Python/Projects/Automation/ytDownload/Downloaded_YouTube_Vids')
"""
# Imports
from pytube import YouTube
from moviepy.editor import AudioFileClip
import os
import sys

if len(sys.argv) > 1:
    link = sys.argv[1]
else:
    print("You need to provide a YouTube link as a command line argument.")
    sys.exit()

yt = YouTube(link)

print("Title: ", yt.title)
print("Views: ", yt.views)

yd = yt.streams.get_audio_only()
download_path = '/Users/avyukt/Desktop/Python/Projects/Automation/ytDownload/Downloaded_YouTube_Vids'
filename = yd.download(download_path)

# Convert mp4 audio to mp3
audio = AudioFileClip(filename)
mp3_filename = os.path.join(download_path, yt.title + ".mp3")
audio.write_audiofile(mp3_filename)
