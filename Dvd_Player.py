import os
import time
import vlc


def dvd_inserted(device="/dev/sr0"):
    return os.path.exists(device) and os.access(device, os.R_OK)

def play_dvd():
    # Initialise player
    instance = vlc.Instance('--fullscreen', '--play-and-exit')
    player = instance.media_player_new()
    player.set_fullscreen(True)
    media = instance.media_new("dvd://")
    player.set_media(media)
    player.play()
    time.sleep(2)
    
    # Get list of video tracks
    title_count = player.get_title_count()
    print(title_count)

    # Find Longest track
    longest_title = -1
    longest_duration = 0

    for t in range(title_count):
        player.set_title(t)
        time.sleep(0.1)
        length = player.get_length()
        print(f"Title {t}: length = {length/1000:.2f} s")
        
        if length > longest_duration:
            longest_duration = length
            longest_title = t
    
    # Play longest track
    player.set_title(longest_title)
    player.play()
    return player

player = None

while True:
    if dvd_inserted():
        if not player:  # only start once per insert
            print("DVD detected! Starting VLC...")
            player = play_dvd()
            time.sleep(60)
            player.stop()
    else:
        player = None  # reset when disc removed
    time.sleep(2)  # check every 2s

    #Test