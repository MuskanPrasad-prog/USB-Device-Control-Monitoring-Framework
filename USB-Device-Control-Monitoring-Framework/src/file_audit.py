from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from src.logger import log_event


class USBFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        log_event(f"File created on USB: {event.src_path}")

    def on_deleted(self, event):
        log_event(f"File deleted from USB: {event.src_path}")
