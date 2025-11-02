from .url_shortener_uuid import URLShortenerUUID

UUID = "UUID"
URL_SHORTENER_CLASSES = [
    UUID
]

class URLShortenerFactory():
    def get_url_shortener(class_name):
        match class_name:
            case c if c == UUID:
                return URLShortenerUUID()
            case _:
                raise InvalidArgumentException("Invalid URL Shortener class type")