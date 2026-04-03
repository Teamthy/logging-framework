from .handler import Handler

class FileHandler(Handler):
    def __init__(self, level, filename):
        super().__init__(level)
        self.filename = filename

    def emit(self, record):
        with open(self.filename, "a") as f:
            f.write(f"[{record.timestamp}] {record.level.name}: {record.message}\n")