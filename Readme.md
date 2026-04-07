# commitai 🤖

> AI-powered git commit messages — powered by Google Gemini (free!)

No more staring at the terminal wondering what to write. `commitai` reads your staged diff and generates a meaningful commit message in seconds.

---

## ✨ Demo

```bash
$ git add .
$ commitai

Staged files: src/auth.py, tests/test_auth.py
Analyzing changes...

Suggested commit message:

   feat(auth): add JWT token refresh logic with expiry validation

What do you want to do? [Y]es / [e]dit / [r]egenerate / [n]o:
```

---

## Installation

```bash
pip install commitai
```

Or install from source:

```bash
git clone https://github.com/yourusername/commitai
cd commitai
pip install -e .
```

---

## Setup

1. Get a **free** Gemini API key at [aistudio.google.com](https://aistudio.google.com/app/apikey)

2. Set your API key (pick one):

```bash
# Option A: Environment variable (add to ~/.bashrc or ~/.zshrc)
export GEMINI_API_KEY=your_key_here

# Option B: Config file
echo "GEMINI_API_KEY=your_key_here" >> ~/.commitai
```

---

## Usage

```bash
# Basic usage — stage your files first!
git add .
commitai

# Auto-commit without prompting
commitai --yes

# Choose a commit style
commitai --type conventional   # feat(scope): message  (default)
commitai --type simple         # Plain English message
commitai --type emoji          # ✨ message with emoji

# Just copy the message to clipboard, don't commit
commitai --copy
```

### Options

| Flag | Short | Description |
|------|-------|-------------|
| `--yes` | `-y` | Skip prompt and commit immediately |
| `--type` | `-t` | Message style: `conventional`, `simple`, `emoji` |
| `--copy` | `-c` | Copy to clipboard instead of committing |

---

## Commit Styles

### Conventional (default)
```
feat(auth): add Google OAuth login support
fix(api): handle null response from payment gateway
docs(readme): update installation instructions
```

### Simple
```
Add Google OAuth login support
Fix null response crash in payment gateway
Update installation instructions
```

### Emoji (gitmoji)
```
✨ Add Google OAuth login support
🐛 Fix null response crash in payment gateway
📝 Update installation instructions
```

---

## Privacy

Your diff is sent to the Google Gemini API to generate the commit message. No data is stored or logged by this tool. See [Google's privacy policy](https://policies.google.com/privacy) for how Gemini handles API data.

---

## Contributing

PRs are welcome! Here's how to get started:

```bash
git clone https://github.com/yourusername/commitai
cd commitai
pip install -e .
```

Ideas for contributions:
- Support for more AI providers (Ollama for local/offline use!)
- Git hooks integration
- Config file for default style preferences
- Multi-language support

---

## License

MIT — free to use, modify, and distribute.