import pytest

from reusable_gui.windows.settings_window import (
    build_hotkey_combo,
    build_modifier_preview,
)
from src.core.hotkey.global_hotkey_listener import parse_hotkey_string

CTRL = 0x0004
SHIFT = 0x0001
NUMLOCK = 0x0008
WIN_ALT = 0x20000


@pytest.mark.parametrize(
    ("keysym", "char", "state", "platform", "expected"),
    [
        ("F", "\x06", CTRL | SHIFT, "win32", "Ctrl+Shift+F"),
        ("f", "\x06", CTRL | SHIFT | NUMLOCK, "win32", "Ctrl+Shift+F"),
        ("e", "e", CTRL | WIN_ALT, "win32", "Ctrl+Alt+E"),
        ("e", "e", WIN_ALT | NUMLOCK, "win32", "Alt+E"),
        ("f", "", CTRL | NUMLOCK, "linux", "Ctrl+Alt+F"),
        ("f", "", 0x0008 | SHIFT, "darwin", "Shift+Cmd+F"),
    ],
)
def test_build_hotkey_combo(keysym, char, state, platform, expected) -> None:
    assert build_hotkey_combo(keysym, char, state, platform) == expected


@pytest.mark.parametrize(
    ("keysym", "state"),
    [("Control_L", CTRL), ("f", 0), ("F5", CTRL), ("space", CTRL)],
)
def test_build_hotkey_combo_ignored(keysym, state) -> None:
    assert build_hotkey_combo(keysym, "", state, "win32") is None


@pytest.mark.parametrize(
    ("keysym", "state", "pressed", "expected"),
    [
        ("Alt_L", 0x0, True, "Alt+"),
        ("Control_L", 0x0, True, "Ctrl+"),
        ("Alt_L", 0x4, True, "Ctrl+Alt+"),
        ("Shift_L", 0x4, True, "Ctrl+Shift+"),
        ("Alt_L", WIN_ALT | CTRL, False, "Ctrl+"),
        ("Alt_L", WIN_ALT, False, ""),
    ],
)
def test_build_modifier_preview(keysym, state, pressed, expected) -> None:
    assert build_modifier_preview(keysym, state, pressed, "win32") == expected


def test_windows_result_is_parsable() -> None:
    combo = build_hotkey_combo("f", "\x06", CTRL | SHIFT | NUMLOCK, "win32")
    assert combo is not None
    parse_hotkey_string(combo, "win32")
