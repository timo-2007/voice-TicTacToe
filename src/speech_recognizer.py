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

    def listen(self) -> str:
        """Records input and returns the recognized text"""
        if not self.use_voice:
            return input("Your move (1-9): ")
        
        with sr.Microphone() as source:
            print("Say move")
            audio = self._recognizer.listen(source)
        try:
            return self._recognizer.recognize_google(
                audio, language=self.language)
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            print("An error occured while trying to process input")
            return ""