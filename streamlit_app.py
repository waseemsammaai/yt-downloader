import streamlit as st
from pytube import Playlist, YouTube
import time
import os
import re
import webbrowser

def sanitize_filename(filename):
    # Remove invalid characters and replace spaces with underscores
    return re.sub(r'[\\/*?:"<>|]', "", filename.replace(" ", "_"))

def download_video(URL, save_folder):
    try:
        video = YouTube(URL)
        video_title = sanitize_filename(video.title)
        video_filename = f"{video_title}.mp4"
        file_path = os.path.join(save_folder, video_filename)
        
        st.write(f"Checking if file {file_path} exists...")
        if os.path.exists(file_path):
            st.write("File exists. Skipping download.")
            return
        else:
            st.write("File does not exist. Proceeding with download.")

        st.write(f"\nDownloading your File: {video_title}")

        if not os.path.exists(save_folder):
            os.makedirs(save_folder)

        st.write("Downloading video...")
        video.streams.get_highest_resolution().download(output_path=save_folder, filename=video_title)
        st.write('Hurray! Successfully Downloaded')

        # Display the folder location where the video is saved
        st.write(f"Video downloaded at: {save_folder}")

    except Exception as e:
        st.write("Error occurred while downloading the video:", str(e))

    return True

def open_downloads_folder(save_folder):
    # Open the folder where the videos are downloaded
    webbrowser.open(save_folder)

def main():
    st.title("YouTube Downloader")
    download_type = st.selectbox("What do you want to download?", ["Single Video", "Playlist"])

    if download_type == "Single Video":
        URL = st.text_input("Enter the YouTube video URL")
        save_folder = st.text_input("Enter the folder path where you want to save the video")
        if st.button("Download Video"):
            if download_video(URL, save_folder):
                st.write("Do you want to download another video?")
                # Add option to open downloaded folder
                if st.button("Open Downloaded Folder"):
                    open_downloads_folder(save_folder)
    else:
        playlist_url = st.text_input("Enter the YouTube playlist URL")
        save_folder = st.text_input("Enter the folder path where you want to save the videos")
        if st.button("Download Playlist"):
            if download_playlist(playlist_url, save_folder):
                st.write("Do you want to download another playlist?")
                # Add option to open downloaded folder
                if st.button("Open Downloaded Folder"):
                    open_downloads_folder(save_folder)

if __name__ == "__main__":
    main()
