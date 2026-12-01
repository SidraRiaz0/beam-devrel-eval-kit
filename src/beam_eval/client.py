"""OpenAI-compatible client for the hosted Beam API. Stdlib only.

No default base URL is baked in: set REFLECTION_BASE_URL from the
Reflection platform docs, and REFLECTION_API_KEY in .env. The client
refuses to run without both, so a misconfiguration fails loudly
instead of calling the wrong host.
"""
import json
import os
import urllib.request

MODEL = os.environ.get("BEAM_MODEL", "Beam-1.0-501B-A23B")


def _config():
    base = os.environ.get("REFLECTION_BASE_URL", "").rstrip("/")
    key = os.environ.get("REFLECTION_API_KEY", "")
    if not base or not key:
        raise RuntimeError(
            "Set REFLECTION_BASE_URL and REFLECTION_API_KEY in .env "
            "(see .env.example). No Beam call is made without them."
        )
    return base, key


def load_env(path=".env"):
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def complete(system, user, temperature=0.2, model=None):
    """One chat completion. Returns (text, usage_dict)."""
    base, key = _config()
    model = model or MODEL
    payload = json.dumps({
        "model": model,
        "temperature": temperature,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }).encode("utf-8")
    req = urllib.request.Request(
        base + "/chat/completions",
        data=payload,
        headers={"Authorization": "Bearer " + key,
                 "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.load(resp)
    msg = data["choices"][0]["message"]["content"]
    return msg, data.get("usage", {})
