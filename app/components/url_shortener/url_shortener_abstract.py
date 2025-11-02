from abc import ABC, abstractmethod

class URLShortenerAbstract(ABC):
    @abstractmethod
    def shorten_url(url):
        pass