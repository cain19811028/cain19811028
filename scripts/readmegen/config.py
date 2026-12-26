"""Everything personal on the profile page. Edit freely; the workflow picks it up."""

LOGIN = "cain19811028"

# Hero card ("Claude Code welcome screen").
GREETING = "Welcome back, Cain!"
DISPLAY_NAME = "Hung-Chun Chen · 諶宏軍"
WORKDIR = "~/github/cain19811028"
CURRENTLY = [
    ("pairing with", "Claude Code"),
]
# Typed one after another in the hero's prompt box. {years} = whole years on GitHub.
PROMPTS = [
    "summarize my {years} years on GitHub",
    "regenerate this profile every 6 hours",
    "say hi to whoever is reading this",
]

# Repos never shown in "Recent activity" (bot commits or retired notebooks).
HIDDEN_REPOS = {LOGIN, "go-notebook", "python-notebook"}
