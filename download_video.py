"""Download a video from a direct URL and save it with the right file extension.

Usage:
    pip install requests
    python download_video.py
"""

import mimetypes
import sys

import requests

URL = (
    "https://cdn.builder.io/o/assets%2Facabda4a1104467f93cbad15a924c9a3"
    "%2Fc6a3513f937b43d2978be3948b880ff9?alt=media"
    "&token=6ad83bff-f98c-43c5-8fd3-3a4d0941b206"
    "&apiKey=acabda4a1104467f93cbad15a924c9a3"
)
OUTPUT_NAME = "sevenrooms-intro"


def download(url: str, name: str) -> str:
    headers = {"User-Agent": "Mozilla/5.0"}
    with requests.get(url, headers=headers, stream=True, timeout=60) as response:
        response.raise_for_status()

        # Pick the extension from the server's content type (e.g. video/mp4 -> .mp4).
        content_type = response.headers.get("Content-Type", "").split(";")[0].strip()
        extension = mimetypes.guess_extension(content_type) or ".mp4"
        filename = name + extension

        total = int(response.headers.get("Content-Length", 0))
        downloaded = 0
        with open(filename, "wb") as file:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                file.write(chunk)
                downloaded += len(chunk)
                if total:
                    print(f"\rDownloading {filename}: {downloaded * 100 // total}%", end="")

    print(f"\nSaved {filename} ({downloaded / 1_000_000:.1f} MB, type: {content_type or 'unknown'})")
    return filename


if __name__ == "__main__":
    try:
        download(URL, OUTPUT_NAME)
    except requests.HTTPError as error:
        sys.exit(f"Download failed: {error}. The link's token may have expired; "
                 "copy a fresh video link from sevenrooms.com.")
