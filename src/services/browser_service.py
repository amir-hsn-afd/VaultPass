import webbrowser


class BrowserService:
    """
    Responsible for opening URLs in the default web browser.
    """

    @staticmethod
    def open(url: str) -> None:
        webbrowser.open(url)