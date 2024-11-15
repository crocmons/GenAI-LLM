from crewai_tools import YoutubeChannelSearchTool
import os
from dotenv import load_dotenv
load_dotenv()


yt_tool = YoutubeChannelSearchTool(
    youtube_channel_handle='@bhancock_ai'
    
    )