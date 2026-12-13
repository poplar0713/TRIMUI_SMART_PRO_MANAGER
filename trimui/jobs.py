"""Run blocking filesystem operations outside the GUI event loop."""
from PySide6.QtCore import QObject, QRunnable, QThreadPool, Signal, Slot


class Signals(QObject):
    # Keep the receiver alive until the queued delivery on the main thread.
    # QThreadPool destroys the runnable as soon as run() returns.
    active = set()
    finished = Signal(object, object)
    # Byte counts can exceed the 32-bit range of Qt's int.
    progress = Signal(object, object)

    def __init__(self, on_result, on_progress):
        super().__init__()
        self.callback = on_result
        self.finished.connect(self.dispatch)
        if on_progress:
            self.progress.connect(on_progress)

    @Slot(object, object)
    def dispatch(self, result, error):
        self.active.discard(self)
        self.callback(result, error)


class Task(QRunnable):
    def __init__(self, func, on_result, on_progress=None):
        super().__init__()
        self.func = func
        self.signals = Signals(on_result, on_progress)
        self.report = self.signals.progress.emit if on_progress else None

    @Slot()
    def run(self):
        self.signals.active.add(self.signals)
        try:
            result = self.func(self.report) if self.report else self.func()
        except Exception as exc:
            self.signals.finished.emit(None, exc)
        else:
            self.signals.finished.emit(result, None)


def submit(func, on_result, on_progress=None):
    QThreadPool.globalInstance().start(Task(func, on_result, on_progress))
