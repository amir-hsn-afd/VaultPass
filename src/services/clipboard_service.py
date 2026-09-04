import tkinter as tk
import pyperclip


class ClipboardService:
    """
    Responsible for clipboard operations.
    """

    def __init__(self, master):
        self.master = master
        self._clear_job = None

    def copy(
        self,
        text: str,
        clear_after_seconds: int = 0,
    ) -> None:
        """
        Copy text to the system clipboard.

        If clear_after_seconds is greater than zero,
        the clipboard will be cleared automatically
        after the specified number of seconds.
        """

        self.clear()

        pyperclip.copy(text)

        if clear_after_seconds > 0:
            self._clear_job = self.master.after(
                clear_after_seconds * 1000,
                self.clear,
            )

    def clear(self) -> None:
        """
        Clear the system clipboard.
        """

        if self._clear_job is not None:
            try:
                self.master.after_cancel(self._clear_job)
            except tk.TclError:
                pass

            self._clear_job = None

        try:
            pyperclip.copy("")
        except pyperclip.PyperclipException:
            pass