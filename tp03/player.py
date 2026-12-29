from abc import ABC, abstractmethod

# Audio source contract
class Source(ABC):
    @abstractmethod
    def play(self) -> str:
        """Return a playback status message without printing."""
        ...


# Concrete playback strategies
class Mp3(Source): 
    def play(self) -> str:
        return "Playing MP3"
    
class Cd(Source):
    def play(self) -> str:
        return "Playing CD"

class Console(Source):
    def play(self) -> str:
        return "Playing Console"

class Vinyl(Source):
    def play(self) -> str:
        return "Playing Vinyl"

# Audio player using the Strategy pattern
class Player:
    """Audio player delegating playback to a Source strategy."""
    
    def __init__(self, source: Source | None = None) -> None:
        self._source: Source = source if source is not None else Mp3()

    def play(self) -> str:
        return self._source.play()
     
    # Switch active source at runtime
    def change_source(self, source: Source) -> None:
        self._source = source

