from pytubefix import Playlist, YouTube # type: ignore
from pytubefix.cli import on_progress

ask = input('playlist (pl), video or video list (vl), S to exit the program: ')

while True:
    if ask == 'pl':
        try:
            url = input('URL: ')
            pl = Playlist(url)

            for x, video in enumerate(pl.videos):
                print(f'Getting streams for video...{x}')
                stream = video.streams.get_highest_resolution()
                print(f'Downloading video...{x}')
                stream.download('C:/Users/Omistaja/Desktop/python/YouTube_downloader/all videos')
                print('Done!')
            break
        except:
            print(f"There was an error downloading video {x}")

    elif ask == 'video':
        try:
            url = input('URL: ')
            print('Getting streams...')
            streams = YouTube(url, use_oauth=True, allow_oauth_cache=True, on_progress_callback=on_progress).streams.get_highest_resolution()
            print('Downloading...')
            streams.download('C:/Users/Omistaja/Desktop/python/YouTube_downloader/all videos')
            print('Done!')
            exit_p = input('Close program? (ENTER):')
            if exit_p == '':
                break
        except:
            print("There was an issue downloading the video. Please try again or try to update pytubefix.")
            exit = input("To exit the program press Enter.")
            if exit == '':
                break

    elif ask == 'vl':
        
        video_list = []
        while True:
            ask2 = input('URL or Stop (STOP): ')
            if ask2 == 'STOP':
                break
            elif ask2 == '':
                continue
            else:
                video_list.append(str(ask2))
        try:
            for i, video in enumerate(video_list):
                print(f'Getting streams for video {i}...')
                Streams = YouTube(video, on_progress_callback=on_progress).streams.get_highest_resolution()
                print(f'Downloading video {i}...')
                Streams.download('C:/Users/Omistaja/Desktop/python/YouTube_downloader/all videos')
                print('Done!')
        except:
            print(f"There was an issue downloading video {i}.")

    elif ask == 'S':
        print('Closing...')
        break

    else:
        print("Unknown command, please try again.")
        ask = input('playlist (pl), video or video list (vl): ')

