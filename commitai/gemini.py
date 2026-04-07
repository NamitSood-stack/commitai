import os
import sys
import urllib.request
import urllib.error
import json

GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

STYLE_INSTRUCTIONS = {
    "conventional": """Use Conventional Commits format: <type>(<scope>): <description>
Types: feat, fix, docs, style, refactor, test, chore, perf, ci, build
Example: feat(auth): add Google OAuth login support
Keep the subject line under 72 characters.""",

    "simple": """Write a clear, plain English commit message.
No special format needed — just describe what changed and why.
Example: Add login with Google support
Keep it under 72 characters.""",

    "emoji": """Use gitmoji style: start with a relevant emoji, then describe the change.
Example: ✨ Add Google OAuth login support
Common emojis: ✨ new feature, 🐛 bug fix, 📝 docs, ♻️ refactor, 🎨 style, ✅ tests, 🔧 config
Keep it under 72 characters."""
}

def get_api_key():
    """Get Gemini API key from environment or ~/.commitai config."""
    key = os.environ.get("GEMINI_API_KEY")
    if key:
        return key

    config_path = os.path.expanduser("~/.commitai")
    if os.path.exists(config_path):
        with open(config_path) as f:
            for line in f:
                if line.startswith("GEMINI_API_KEY="):
                    return line.strip().split("=", 1)[1]

    print("Gemini API key not found!")
    print("\nSet it in one of these ways:")
    print("  1. Export it:   export GEMINI_API_KEY=your_key_here")
    print("  2. Config file: echo 'GEMINI_API_KEY=your_key_here' >> ~/.commitai")
    print("\nGet a free key at: https://aistudio.google.com/app/apikey\n")
    sys.exit(1)

def build_prompt(diff: str, style: str) -> str:
    style_guide = STYLE_INSTRUCTIONS.get(style, STYLE_INSTRUCTIONS["conventional"])
    # Truncate diff if too large
    max_diff_chars = 12000
    if len(diff) > max_diff_chars:
        diff = diff[:max_diff_chars] + "\n... (diff truncated)"

    return f"""You are an expert developer writing a git commit message.

Analyze this git diff and write a commit message for it.

{style_guide}

Rules:
- Be specific about what changed, not generic
- Focus on the "what" and "why", not the "how"
- Do NOT include backticks, quotes, or markdown
- Output ONLY the commit message, nothing else

Git diff:
{diff}"""

def generate_commit_message(diff: str, style: str = "conventional") -> str:
    api_key = get_api_key()
    prompt = build_prompt(diff, style)

    payload = json.dumps({
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ],
        "generationConfig": {
            "temperature": 0.4,
            "maxOutputTokens": 150
        }
    }).encode("utf-8")

    url = f"{GEMINI_API_URL}?key={api_key}"
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode())
            message = data["candidates"][0]["content"]["parts"][0]["text"].strip()
            # Clean up any accidental backticks or quotes
            message = message.strip("`\"'")
            return message

    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        try:
            error_data = json.loads(error_body)
            error_msg = error_data.get("error", {}).get("message", "Unknown error")
        except Exception:
            error_msg = error_body
        print(f"Gemini API error: {error_msg}")
        return None

    except Exception as e:
        print(f"Unexpected error: {e}")
        return None