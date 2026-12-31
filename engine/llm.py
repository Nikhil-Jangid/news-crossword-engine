"""One place for every model call. Swap `ask` to use a different provider."""
import json, os, subprocess, tempfile, threading, time

CREATOR, CHECKER, PLAYER = "claude-opus-5-6", "claude-sonnet-5-6", "claude-haiku-5-5"
_slots = threading.Semaphore(6)


def obj(**props):
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


def arr(item):
    return {"type": "array", "items": item}


STR, INT, BOOL = {"type": "string"}, {"type": "integer"}, {"type": "boolean"}


def ask(model, system, user, schema, effort="medium", tries=4):
    """Fresh, isolated Claude Code process: no tools, plugins, memory, or saved session."""
    error = ""
    for attempt in range(tries):
        with _slots, tempfile.TemporaryDirectory(prefix="work-") as cwd:
            path = os.path.join(cwd, "system.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(system)
            cmd = ["claude", "-p", "--safe-mode", "--tools", "", "--strict-mcp-config",
                   "--no-session-persistence", "--model", model, "--effort", effort,
                   "--system-prompt-file", path, "--output-format", "json",
                   "--json-schema", json.dumps(schema)]
            try:
                p = subprocess.run(cmd, input=user, capture_output=True, text=True, cwd=cwd, timeout=420)
                out = json.loads(p.stdout)
                out = out[-1] if isinstance(out, list) else out
                if not out.get("is_error") and isinstance(out.get("structured_output"), dict):
                    return out["structured_output"]
                error = str(out.get("result"))[:300]
            except subprocess.TimeoutExpired:
                error = "timed out"
            except json.JSONDecodeError:
                error = (p.stderr or p.stdout)[:300]
        time.sleep(3 * 2 ** attempt)
    raise RuntimeError(f"{model} failed {tries} times: {error}\nRe-run the same command to resume.")
