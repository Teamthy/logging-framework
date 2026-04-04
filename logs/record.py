from datetime import datetime
from .levels import LogLevel

class LogRecord:
    def __init__(self, level: LogLevel, message: str):
        """
        Represents a single log message with its level and timestamp.
        """
        self.level = level
        self.message = message
        self.timestamp = datetime.now()