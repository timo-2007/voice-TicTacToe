"""Contains the SpeechRecognizer class for voice inputs"""

try:
    import speech_recognition as sr
except ImportError:
    sr = None

class SpeechRecognizer:
    """Wraps the speech recognition and returns recognized text"""

    def __init__(self, language: str = "de-DE",
                 use_voice: bool = True) -> None:
        """Initializes the speech recognition

        :param language: language for recognition, e.g. "de-DE" 
        :param use_voice: True for microphone, False for text input
        """
        self.language = language
        self.use_voice = use_voice and sr is not None
        if self.use_voice:
            self._recognizer = sr.Recognizer()
            