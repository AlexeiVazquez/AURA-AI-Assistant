import re
import unicodedata


class WakeWord:
    """
    Wake word detection for AURA.
    Detección de palabra de activación para AURA.
    """

    def __init__(self, name="AURA"):
        self.name = name.lower()

        self.pattern = re.compile(
            rf"^\s*(?:(?:hola|oye|hey)[\s,]+)?"
            rf"{re.escape(self.name)}\b"
            rf"[\s,.:;!?¿¡-]*",
            re.IGNORECASE
        )

    def normalize(self, text: str) -> str:
        """Normalize recognized text."""

        text = unicodedata.normalize("NFKC", text)

        return text.lower().strip()

    def detect(self, text: str) -> bool:
        """Check whether the assistant was called."""

        normalized = self.normalize(text)

        return bool(self.pattern.match(normalized))

    def extract_command(self, text: str) -> str:
        """Extract the command after the wake word."""

        normalized = self.normalize(text)

        match = self.pattern.match(normalized)

        if not match:
            return ""

        return normalized[match.end():].strip()
