from .handler import Handler

class ConsoleHandler(Handler):
    def emit(self, record):
        print(f"[{record.timestamp}] {record.level.name}: {record.message}")