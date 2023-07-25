import streamlit as st
from youtube_dl import YoutubeDL
import time
import os
import re

def sanitize_filename(filename):
    return re.sub(r'[\\/*?:"<>|]', "", filename.replace(" ", "_"))

def download_video(URL):
    try:
        ydl_opts = {
            'outtmpl': sanitize_filename(URL.split('=')[-1]) + '.mp4',
        }
        with YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(URL, download=True)    
            video_title = sanitize_filename(info_dict.get('title', None))

        st.write(f"\nDownloading your File: {video_title}")

        st.write("Downloading video...")
        # The file is downloaded in the next line
        st.write('Hurray! Successfully Downloaded')

        video_filename = f"{video_title}.mp4"

        with open(video_filename, "rb") as file:
            btn = st.download_button(
                label="Download Video",
                data=file,
                file_name=video_filename,
                mime="video/mp4",
            )
        
        # Remove the video file after serving it to the user
        os.remove(video_filename)
    except Exception as e:
        st.write("Error occurred while downloading the video:", str(e))

def main():
    st.title("YouTube Downloader")
    download_type = st.selectbox("What do you want to download?", ["Single Video", "Playlist"])

    if download_type == "Single Video":
        URL = st.text_input("Enter the YouTube video URL")
        if st.button("Download Video"):
            download_video(URL)
            st.write("Do you want to download another video?")
    else:
        st.write("Downloading playlists is currently not supported")

if __name__ == "__main__":
    main()
