"""
Conversation logger — writes full chat transcripts to logs/conversations/.
One file per session.
"""
import os
from datetime import datetime

CONV_LOGS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "logs", "conversations"
)
os.makedirs(CONV_LOGS_DIR, exist_ok=True)


def _session_log_path(session_key: str) -> str:
    safe_key = session_key.replace("/", "_").replace("\\", "_")[:64]
    return os.path.join(CONV_LOGS_DIR, f"{safe_key}.log")


def log_turn(
    session_key: str,
    role: str,
    content: str,
    context: dict = None,
    cost_usd: float = None,
    input_tokens: int = None,
    output_tokens: int = None,
    destinations_found: int = None
) -> None:
    try:
        path = _session_log_path(session_key)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(path, "a", encoding="utf-8") as f:
            if role == "user":
                f.write(f"\n{'='*70}\n")
                f.write(f"[{now}] USER:\n{content}\n")
            elif role == "assistant":
                f.write(f"\n[{now}] ATLAS:\n{content}\n")
                if cost_usd is not None:
                    f.write(f"  >> Cost: ${cost_usd:.5f} | Tokens: {input_tokens}↑ {output_tokens}↓")
                    if destinations_found is not None:
                        f.write(f" | Destinations found: {destinations_found}")
                    f.write("\n")
            elif role == "context":
                f.write(f"\n[{now}] CONTEXT SNAPSHOT:\n")
                if context:
                    for k, v in context.items():
                        if v is not None:
                            f.write(f"  {k}: {v}\n")
            elif role == "error":
                f.write(f"\n[{now}] ERROR: {content}\n")
    except Exception:
        pass


def log_session_start(session_key: str, is_new: bool) -> None:
    try:
        path = _session_log_path(session_key)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(path, "a", encoding="utf-8") as f:
            status = "NEW SESSION" if is_new else "SESSION RESUMED"
            f.write(f"\n{'#'*70}\n")
            f.write(f"# {status}: {session_key}\n")
            f.write(f"# Started: {now}\n")
            f.write(f"{'#'*70}\n")
    except Exception:
        pass
