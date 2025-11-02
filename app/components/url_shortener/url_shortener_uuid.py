from .url_shortener_abstract import URLShortenerAbstract
import uuid

class URLShortenerUUID(URLShortenerAbstract):
    def shorten_url(self, url):
        return str(uuid.uuid4())[:6]