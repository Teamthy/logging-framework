from .handler import Handler

class EmailHandler(Handler):
    def emit(self, record):
        print(f"EMAIL ALERT: {record.message}")