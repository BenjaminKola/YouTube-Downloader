import pytube as pt
import os

ask = input('Single video (video), list of videos (video list) or playlist (pl)?: ')

if ask == 'video':
    url = input('Write url: ')
    print('Getting the video...')
    video = pt.YouTube(url)
    stream = video.streams.get_highest_resolution()
    print(stream)
    print('Downloading...')
    stream.download()
    print('Done!')

    open_in_file = input('Want to open in folder? (y/n): ')

    if open_in_file == 'y':
        path = 'C:/Users/Omistaja/Desktop/python/Youtube_downloader/all videos'
        path = os.path.realpath(path)
        os.startfile(path)

elif ask == 'video list':
    video_list = []

    while True:
        url = input('Write url, terminate by STOP: ')

        if url == 'STOP':
            break
        video_list.append(url)

    for x, video in enumerate(video_list):
        v = pt.YouTube(video)
        stream = v.streams.get_highest_resolution()
        stream.download()
        print(f'Downloading video {x + 1}...')
    print('Done!')
    while True:
        open_in_folder = input('Want to open in folder? (y/n): ')
        if open_in_folder == 'y':
            path = 'C:/Users/Omistaja/Desktop/python/Youtube_downloader/all videos'
            path = os.path.realpath(path)
            os.startfile(path)
            break
        elif open_in_folder == 'n':
            print("Then it's done!")
            break
        else:
            print('Valid input.')
            continue

elif ask == 'pl':
    url = input('URL?: ')
    print(type(url))
    playlist = pt.Playlist(url)
    for x, video in enumerate(playlist):
        try:
            v = pt.YouTube(video)
            print(f'Getting video {x + 1}...')
            stream = v.streams.get_highest_resolution()
            stream.download(f'episode {x + 1}')
        except:
            print('Something went wrong.')
            continue
    print('Done!')
    open_in_folder = input('Open in folder? (y/n): ')
    if open_in_folder == 'y':
        path = 'C:/Users/Omistaja/Desktop/python/Youtube_downloader/all videos'
        path = os.path.realpath(path)
        os.startfile(path)
    else:
        print("Then it's done!")