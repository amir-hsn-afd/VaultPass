import tkinter as tk
from unittest.mock import Mock, patch

from src.services.clipboard_service import ClipboardService


def test_copy_copies_text_to_clipboard():
    master = Mock()
    service = ClipboardService(master)

    with patch("src.services.clipboard_service.pyperclip.copy") as mock_copy:
        service.copy("My secret text")

    assert mock_copy.call_args_list[-1].args == ("My secret text",)


def test_copy_schedules_clipboard_clear():
    master = Mock()
    master.after.return_value = "job-123"

    service = ClipboardService(master)

    with patch("src.services.clipboard_service.pyperclip.copy"):
        service.copy("My secret text", clear_after_seconds=10)

    master.after.assert_called_once_with(
        10000,
        service.clear,
    )

    assert service._clear_job == "job-123"


def test_clear_cancels_scheduled_clear_job():
    master = Mock()
    service = ClipboardService(master)

    service._clear_job = "job-123"

    with patch("src.services.clipboard_service.pyperclip.copy"):
        service.clear()

    master.after_cancel.assert_called_once_with("job-123")
    assert service._clear_job is None


def test_copy_does_not_schedule_clear_when_seconds_is_zero():
    master = Mock()
    service = ClipboardService(master)

    with patch("src.services.clipboard_service.pyperclip.copy"):
        service.copy("My secret text", clear_after_seconds=0)

    master.after.assert_not_called()
    assert service._clear_job is None


def test_clear_clears_clipboard():
    master = Mock()
    service = ClipboardService(master)

    with patch("src.services.clipboard_service.pyperclip.copy") as mock_copy:
        service.clear()

    mock_copy.assert_called_once_with("")


def test_clear_ignores_tcl_error_when_canceling_job():
    master = Mock()
    service = ClipboardService(master)

    service._clear_job = "job-123"

    master.after_cancel.side_effect = tk.TclError

    with patch("src.services.clipboard_service.pyperclip.copy") as mock_copy:
        service.clear()

    assert service._clear_job is None
    mock_copy.assert_called_once_with("")