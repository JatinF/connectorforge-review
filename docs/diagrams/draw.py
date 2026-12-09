"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "ConnectorForge Review: a skills package and a developer console",
        "subtitle": "The skills review MCP tool definitions you supply. They have no MCP "
        "server and do not scan a live service.",
        "rows": [
            {
                "groups": [
                    {
                        "label": "Plugin marketplace (this repository)",
                        "color": "purple",
                        "frac": 1,
                        "cols": 1,
                        "boxes": [
                            ("cat", ".agents/plugins/\nmarketplace.json", "Git ref main or v0.1.0",
                             "white"),
                            ("pkg", "plugins/connectorforge-review", "plugin.json · skills only",
                             "purple"),
                        ],
                    },
                    {
                        "label": "Skills",
                        "color": "green",
                        "frac": 1,
                        "cols": 1,
                        "boxes": [
                            ("s1", "audit-mcp-tools", "read-only hints, scopes,\ndestructive "
                             "tools", "green"),
                            ("s2", "design-tool-evals", "offline agent–tool evals", "green"),
                            ("s3", "prepare-plugin-release", "check package claims", "green"),
                        ],
                    },
                ]
            },
            {
                "label": "Developer console (apps/developer-console)",
                "color": "blue",
                "chain": True,
                "boxes": [
                    ("br", "Browser", "127.0.0.1:3000", "white"),
                    ("rt", "Next.js route handlers", "catalog · publish · admin\n"
                     "approvals · evaluations", "blue"),
                    ("api", "ConnectorForge FastAPI", "127.0.0.1:8765\nseparate repository",
                     "orange"),
                    ("db", "In-memory SQLite", None, "yellow"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("ev", "Copied eval artifact", "recorded offline evaluation", "white"),
                ],
            },
        ],
        "edges": [
            ("cat", "pkg", None),
            ("pkg", "s2", "contains"),
            ("rt", "ev", "display"),
        ],
        "notes": ["Workstation interface, not a deployed service. Release v0.1.0 attaches the "
                  "skills-only zip."],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
