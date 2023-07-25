import streamlit as st
from pytube import Playlist, YouTube
import time
import os
import re
import base64
import pandas as pd
import tempfile

def sanitize_filename(filename):
    return re.sub(r'[\\/*?:"<>|]', "", filename.replace(" ", "_"))

def download_link(object_to_download, download_filename, download_link_text):
    if isinstance(object_to_download, pd.DataFrame):
        object_to_download = object_to_download.to_csv(index=False)

    b64 = base64.b64encode(object_to_download.encode()).decode()

    return f'<a href="data:file/txt;base64,{b64}" download="{download_filename}">{download_link_text}</a>'

def download_video(URL):
    try:
        video = YouTube(URL)
        video_title = sanitize_filename(video.title)
        video_filename = f"{video_title}.mp4"

        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmpfile:
            file_path = tmpfile.name
        
        st.write(f"\nDownloading your File: {video_title}")

        st.write("Downloading video...")
        video.streams.get_highest_resolution().download(filename=video_title, output_path=file_path)
        st.write('Hurray! Successfully Downloaded')
        
        if os.path.isfile(file_path):
            st.markdown(download_link(file_path, video_filename, 'Click here to download your video!'), unsafe_allow_html=True)
    except Exception as e:
        st.write("Error occurred while downloading the video:", str(e))

def download_playlist(playlist_url):
    try:
        playlist = Playlist(playlist_url)
        st.write(f'Downloading your Playlist: {playlist.title}')

        start_time = time.time()
        total_videos = len(playlist.video_urls)
        downloaded_videos = 0

        for video_url in playlist.video_urls:
            video = YouTube(video_url)
            video_title = sanitize_filename(video.title)
            video_filename = f"{video_title}.mp4"

            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmpfile:
                file_path = tmpfile.name

            st.write(f"Downloading video: {video_title}")
            video.streams.get_highest_resolution().download(filename=video_title, output_path=file_path)
            downloaded_videos += 1
            st.write(f"Downloaded video {downloaded_videos}/{total_videos}")

            if os.path.isfile(file_path):
                st.markdown(download_link(file_path, video_filename, f'Click here to download video {downloaded_videos}!'), unsafe_allow_html=True)

        end_time = time.time()

        st.write(f'Hurray! Successfully Downloaded Playlist: {playlist.title}')
        st.write(f'Total Time Taken: {end_time - start_time:.2f} seconds')
    except Exception as e:
        st.write("Error occurred while processing the playlist:", str(e))

def main():
    st.title("YouTube Downloader")
    download_type = st.selectbox("What do you want to download?", ["Single Video", "Playlist"])

    if download_type == "Single Video":
        URL = st.text_input("Enter the YouTube video URL")
        if st.button("Download Video"):
            download_video(URL)
            st.write("Do you want to download another video?")
    else:
        playlist_url = st.text_input("Enter the YouTube playlist URL")
        if st.button("Download Playlist"):
            download_playlist(playlist_url)
            st.write("Do you want to download another playlist?")

if __name__ == "__main__":
    main()
