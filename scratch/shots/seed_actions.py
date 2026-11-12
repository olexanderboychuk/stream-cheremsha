"""Seed one rich Actions rule into tiktok/app so the rule editor renders, then restore.

Run:  .venv/bin/python scratch/shots/seed_actions.py seed      (writes + backs up)
      .venv/bin/python scratch/shots/seed_actions.py restore   (writes the backup back)
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from PySide6.QtCore import QSettings

from stream_cheremsha.actions.models import (
    RuleV1,
    normalize_ui_rules_layout_v1,
    ruleset_to_json_text,
)
from stream_cheremsha.actions.store import load_rules_bundle

BACKUP = os.path.join(os.path.dirname(__file__), "backup_rules.txt")
KEY = "actions/tiktok/app/rules_json"


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "seed"
    s = QSettings("stream-cheremsha", "cheremsha")
    if mode == "restore":
        raw = open(BACKUP, encoding="utf-8").read()
        s.setValue(KEY, raw)
        s.sync()
        print("restored", len(raw), "chars")
        return

    raw = s.value(KEY, None, str)
    with open(BACKUP, "w", encoding="utf-8") as f:
        f.write(raw if raw is not None else "")
    rules, layout = load_rules_bundle("tiktok", "app")
    rule = RuleV1(
        id="shot-rule-1",
        enabled=True,
        name="Розіграш призу",
        events=({"type": "gift_received", "platform": "tiktok",
                 "params": {"gift_name": "Rose", "min_count": 5}},),
        actions=[
            {"type": "play_sound",
             "params": {"file_path": "/tmp/a.mp3", "volume_percent": 80,
                        "skip_if_same_playing": True, "play_immediately": False,
                        "respect_gift_combo": False}},
            {"type": "simulate_keystrokes",
             "params": {"sequence": "Ctrl+1", "hold_ms": 40, "game_compatibility": False,
                        "use_interception": False, "modifier_ctrl": True,
                        "modifier_alt": False, "modifier_shift": False}},
            {"type": "show_overlay", "params": {"text": "Дякуємо!", "seconds": 6}},
            {"type": "speak_tts", "params": {"text": "Щиро дякуємо за розіграш"}},
        ],
    )
    rules = list(rules) + [rule]
    layout2 = normalize_ui_rules_layout_v1(layout, rules)
    s.setValue(KEY, ruleset_to_json_text(rules, ui_layout=layout2))
    s.sync()
    print("seeded, backup len", len(raw) if raw is not None else 0)


if __name__ == "__main__":
    main()
