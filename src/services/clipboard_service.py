import tkinter as tk


class ClipboardSerivce:
    """
    Responsible for clipboard operations.
    """

    @staticmethod
    def copy(text: str) -> None:
        """
        Copy text to the system clipboard.
        """

        root = tk.Tk()
        root.withdraw()

        try:
            root.clipboard_clear()
            root.clipboard_append(text)
            root.update()
        finally:
            root.destroy()