import customtkinter as ctk


class VaultPassApp(ctk.CTk):
    """
    Root window of the VaultPass application.
    """

    def __init__(self, application):
        super().__init__()

        self.application = application

        self.title("VaultPass")
        self.geometry("1000x650")
        self.minsize(900, 600)

        self.current_frame = None

    def show_frame(self, frame_class, **kwargs):
        """
        Display the requested application frame.
        """

        if self.current_frame is not None:
            self.current_frame.destroy()

        self.current_frame = frame_class(
            self,
            self.application,
            **kwargs,
        )

        self.current_frame.pack(
            fill="both",
            expand=True,
        )