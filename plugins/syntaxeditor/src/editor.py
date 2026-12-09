import json
import re
import tkinter as tk
from pathlib import Path


class ZeltixSyntaxEditor:
    def __init__(self, root: tk.Tk, manifest_path: str = "plugin.json"):
        self.root = root
        self.manifest = self._load_manifest(manifest_path)
        self.root.title(f"{self.manifest['name']} — Zeltix x {self.manifest['collaboration']['partner']}")
        self.root.geometry("850x550")

        self.token_patterns = [
            ("comment", r"#.*"),
            ("macro", r"@[a-zA-Z_][a-zA-Z0-9_]*"),
            ("string", r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\''),
            ("keyword", r"\b(?:macro|import|export|func|let|const|if|else|return|task|build)\b"),
            ("number", r"\b\d+(?:\.\d+)?\b"),
            ("operator", r"[=+\-*/<>!&|]+"),
        ]

        self._setup_ui()
        self._configure_tags()
        self._bind_events()

    def _load_manifest(self, path: str) -> dict:
        manifest_file = Path(path)
        if manifest_file.exists():
            return json.loads(manifest_file.read_text(encoding="utf-8"))
        return {
            "name": "Syntax Editor",
            "collaboration": {"partner": "JetBrains"},
            "theme_tokens": {
                "keyword": "#CC7832",
                "macro": "#BBB529",
                "string": "#6A8759",
                "comment": "#808080",
                "number": "#6897BB",
                "operator": "#A9B7C6",
            },
        }

    def _setup_ui(self):
        self.editor = tk.Text(
            self.root,
            bg="#2B2B2B",
            fg="#A9B7C6",
            insertbackground="#FFFFFF",
            selectbackground="#214283",
            font=("JetBrains Mono", 12),
            undo=True,
            padx=10,
            pady=10,
        )
        self.editor.pack(fill=tk.BOTH, expand=True)

        self.status_bar = tk.Label(
            self.root,
            text="Ready | Engine: JetBrains-PSI-Bridge",
            bg="#3C3F41",
            fg="#BBBBBB",
            anchor="w",
            padx=10,
        )
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)

    def _configure_tags(self):
        tokens = self.manifest.get("theme_tokens", {})
        for token_type, color in tokens.items():
            self.editor.tag_configure(token_type, foreground=color)
        self.editor.tag_configure("error", underline=True, foreground="#FF6B68")

    def _bind_events(self):
        self.editor.bind("<KeyRelease>", self.on_content_change)
        self.editor.bind("<Tab>", self.insert_spaces)

    def insert_spaces(self, event):
        self.editor.insert(tk.INSERT, "    ")
        return "break"

    def on_content_change(self, event=None):
        self.highlight_syntax()
        self.validate_brackets()

    def highlight_syntax(self):
        content = self.editor.get("1.0", tk.END)
        for token_type, _ in self.token_patterns:
            self.editor.tag_remove(token_type, "1.0", tk.END)

        for token_type, pattern in self.token_patterns:
            for match in re.finditer(pattern, content):
                start_idx = f"1.0 + {match.start()} chars"
                end_idx = f"1.0 + {match.end()} chars"
                self.editor.tag_add(token_type, start_idx, end_idx)

    def validate_brackets(self):
        content = self.editor.get("1.0", tk.END)
        self.editor.tag_remove("error", "1.0", tk.END)
        stack = []
        pairs = {")": "(", "]": "[", "}": "{"}

        for idx, char in enumerate(content):
            if char in "([{":
                stack.append((char, idx))
            elif char in ")]}":
                if not stack or stack[-1][0] != pairs[char]:
                    self.editor.tag_add("error", f"1.0 + {idx} chars", f"1.0 + {idx + 1} chars")
                else:
                    stack.pop()

        for _, idx in stack:
            self.editor.tag_add("error", f"1.0 + {idx} chars", f"1.0 + {idx + 1} chars")

        status = "Syntax OK" if not stack else f"Unclosed brackets: {len(stack)}"
        self.status_bar.config(text=f"{status} | Engine: JetBrains-PSI-Bridge")


if __name__ == "__main__":
    app_root = tk.Tk()
    editor = ZeltixSyntaxEditor(app_root)
    sample_code = (
        "# Zeltix Macro Sample\n"
        "@register_macro\n"
        'macro build_target = "release" {\n'
        "    let version = 1.0\n"
        "    if version >= 1.0 {\n"
        '        return "Ready"\n'
        "    }\n"
        "}\n"
    )
    editor.editor.insert("1.0", sample_code)
    editor.on_content_change()
    app_root.mainloop()
          
