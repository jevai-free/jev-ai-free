import argparse
import json


def build_decision_request(mode: str, question: str, choices: list[str] | None = None) -> dict:
    payload = {
        "model": "jev-27b",
        "primitive": mode,
        "question": question,
        "context_limit": 262_144,
    }
    if mode == "choice":
        payload["choices"] = choices or ["route_fast", "escalate", "reject"]
    return payload


def main() -> None:
    ap = argparse.ArgumentParser(description="Format Jev AI System-1 decision request")
    ap.add_argument("--mode", default="noul", choices=["noul", "choice", "score"])
    ap.add_argument("--question", required=True)
    args = ap.parse_args()
    print(json.dumps(build_decision_request(args.mode, args.question), indent=2))


if __name__ == "__main__":
    main()
