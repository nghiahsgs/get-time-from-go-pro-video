#!/usr/bin/env python3
"""
Simple script to get timecode and creation time from GoPro video.
"""

import subprocess
import sys
import json
import os


def get_gopro_time(video_path):
    """Get timecode and creation time from GoPro video."""
    
    if not os.path.exists(video_path):
        print(f"Error: File not found: {video_path}")
        sys.exit(1)
    
    try:
        # Get metadata
        cmd = [
            'ffprobe', '-v', 'quiet',
            '-print_format', 'json',
            '-show_format', '-show_streams',
            video_path
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        
        # Extract timecode
        timecode = None
        for stream in data.get('streams', []):
            tc = stream.get('tags', {}).get('timecode')
            if tc:
                timecode = tc
                break
        
        # Extract creation time (UTC)
        creation_time = data.get('format', {}).get('tags', {}).get('creation_time', 'N/A')
        
        # Print results
        print(f"Timecode:      {timecode if timecode else 'N/A'}")
        print(f"Creation time: {creation_time}")
        
    except FileNotFoundError:
        print("Error: ffprobe not found. Please install ffmpeg.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 get_time.py <video_file>")
        print("\nExample:")
        print("  python3 get_time.py GOPR0359.MP4")
        sys.exit(1)
    
    get_gopro_time(sys.argv[1])


if __name__ == "__main__":
    main()

