import logging ; log = logging.getLogger()
import os
import pathlib
import tempfile
import hashlib
from type.site_data import SiteData

APPDATA = pathlib.Path(os.environ.get('APPDATA', None)) / 'netshort'  # might raise error if env var doesn't exist
APPDATA_IMAGES = APPDATA / 'images'

class Shortcut:
    def __init__(self, url:str, proxies:dict=None):
        self._data = SiteData(url, proxies=proxies)
        self._proxies = proxies
        self._favicon_path:str = None
        self._create_dirs()

    def _create_dirs(self):
        APPDATA_IMAGES.mkdir(parents=True, exist_ok=True)

    def generate(self) -> None:
        #
        # create shortcut and save it to user temp location
        #
        self._save_favicon()

    def _save_favicon(self) -> pathlib.Path|None:
        favicon_content = self._data.get_favicon_bytes() or b''
        favicon_content_hash = hashlib.sha1(favicon_content).hexdigest()[:8]
        # log error and return if 
        if not favicon_content:
            log.info('Favicon content could not be retrieved from site.')
            return None
        
        favicon_path = APPDATA / 'images' / f'{favicon_content_hash}.ico' 
        favicon_path.write_bytes(favicon_content)

        return favicon_path
