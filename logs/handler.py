from abc import ABC, abstractmethod
from .levels import LogLevel
from .record import LogRecord

class Handler(ABC):
    def __init__(self, level: LogLevel):
        self.level = level
        self.next_handler = None

    def set_next(self, handler):
        self.next_handler = handler
        return handler

    def handle(self, record: LogRecord):
        if record.level >= self.level:
            self.emit(record)

        if self.next_handler:
            self.next_handler.handle(record)

    @abstractmethod
    def emit(self, record: LogRecord):
        pass