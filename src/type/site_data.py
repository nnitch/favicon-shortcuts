import logging ; log = logging.getLogger()
import urllib.parse
import requests


class SiteData:
    def __init__(self, url:str, proxies:dict=None):
        self._url = urllib.parse.urlsplit(url)
        self._proxies = proxies
        self.scheme = self._url.scheme
        self.netloc = self._url.netloc
        self.path = self._url.path or '/'
        self.hostname = self._url.hostname
        self.port = self._url.port or (443 if self.scheme == 'https' else 80)

    def get_favicon_bytes(self) -> bytes|None:
        url = f'{self.scheme}://{self.hostname}:{self.port}/favicon.ico'
        r = requests.get(url=url, proxies=self._proxies, timeout=3)
        if 'image' not in r.headers['Content-Type']:
            return None
        return r.content