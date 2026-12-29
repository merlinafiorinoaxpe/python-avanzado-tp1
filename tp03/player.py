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
