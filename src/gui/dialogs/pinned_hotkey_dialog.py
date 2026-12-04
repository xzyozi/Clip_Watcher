from __future__ import annotations

import tkinter as tk
from collections.abc import Callable
from tkinter import ttk

from reusable_gui.windows.settings_window import bind_hotkey_capture


class PinnedHotkeyDialog(tk.Toplevel):
    """ピン留め履歴項目に割り当てるホットキーをキャプチャするダイアログ。"""

    def __init__(
        self,
        master: tk.Misc,
        initial_combo: str | None,
        on_save: Callable[[str], bool],
    ) -> None:
        super().__init__(master)
        self._on_save = on_save
        self._combo = tk.StringVar(value=initial_combo or "")

        self.title("Assign Hotkey")
        self.resizable(False, False)
        if isinstance(master, tk.Wm):
            self.transient(master)
        self.grab_set()

        frame = ttk.Frame(self, padding=12)
        frame.pack(fill=tk.BOTH, expand=True)
        ttk.Label(frame, text="Press a modifier and an alphanumeric key:").pack(
            anchor=tk.W
        )
        entry = ttk.Entry(frame, textvariable=self._combo, width=28, state="readonly")
        entry.pack(fill=tk.X, pady=(6, 12))
        bind_hotkey_capture(entry, self._combo)
        entry.focus_set()

        buttons = ttk.Frame(frame)
        buttons.pack(fill=tk.X)
        ttk.Button(buttons, text="Cancel", command=self.destroy).pack(side=tk.RIGHT)
        ttk.Button(buttons, text="Save", command=self._save).pack(
            side=tk.RIGHT, padx=(0, 6)
        )

    def _save(self) -> None:
        if self._on_save(self._combo.get()):
            self.destroy()
