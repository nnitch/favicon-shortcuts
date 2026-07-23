import logging ; log = logging.getLogger()
logging.basicConfig(level=logging.DEBUG)

import ctypes
import struct
from ctypes.wintypes import BOOL, HWND, HANDLE, UINT, LPVOID
from ctypes import c_size_t as SIZE_T
import requests
from urllib.parse import urlparse

from type.shortcut import Shortcut


def make_appdata_folder() -> str:
    """
    Creates a folder in the user's AppData directory for storing shortcut files.

    :return: The path to the created folder.
    """
    import os
    appdata_path = os.getenv('APPDATA')
    shortcut_folder = os.path.join(appdata_path, 'WebsiteShortcuts')
    os.makedirs(shortcut_folder, exist_ok=True)
    return shortcut_folder





def fetch_url_favicon(url:str) -> bytes:
    # Placeholder implementation - replace with actual favicon fetching logic
    # parse url and fetch the favicon.ico file
    parsed_url = urlparse(url)
    print(parsed_url)
    favicon_url = f"{parsed_url.scheme}://{parsed_url.netloc}/favicon.ico"
    print(f"Fetching favicon from: {favicon_url}")
    favicon_data = requests.get(f"{parsed_url.scheme}://{parsed_url.netloc}/favicon.ico").content
    with open('favicon.ico', 'wb') as f:
        f.write(favicon_data)
        f.close()
    return favicon_data

def make_shortcut_file(url:str, icon_path:str, shortcut_path:str) -> None:
    # Placeholder implementation - replace with actual shortcut creation logic
    print(f"Creating shortcut for {url} with icon {icon_path} at {shortcut_path}")
    # Here you would implement the logic to create a .url file or a Windows shortcut (.lnk) file
    format = f"""[InternetShortcut]
            URL={url}
            IconIndex=0
            HotKey=0
            IDList=
            IconFile={icon_path}
            """.replace('  ', '')
    
    shortcut_path = make_appdata_folder() + '\\' + shortcut_path


def main():
    site_url = input('url: ')

    proxies = {
        'http': 'http://qrm-services:3128',
        'https': 'http://qrm-services:3128'
    }

    shortcut = Shortcut(url=site_url, proxies=proxies)
    shortcut.generate()


    # copy_files_to_clipboard(file_paths)
    # print("File paths copied to clipboard.")


if __name__ == "__main__":
    main()