"""A conservative, sentence-level policy grounding checker."""

import argparse
import json
import re
from pathlib import Path


def sentences(text: str) -> list[str]:
    """Split on sentence endings or newlines. Keep original wording for evidence."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+", text.strip())
            if part.strip()]


def words(text: str) -> list[str]:
    return re.findall(r"[a-z]+|\d+", text.lower())


def content_words(text: str) -> set[str]:
    stop = {"a", "an", "the", "and", "or", "to", "of", "in", "on", "for",
            "is", "are", "can", "be", "within", "with", "you", "your", "have"}
    return set(words(text)) - stop


def contradiction(a: str, b: str) -> bool:
    """Recognize only a narrow explicit 'not' insertion or changed number."""
    x, y = words(a), words(b)
    if "not" in x and "not" not in y and [w for w in x if w != "not"] == y:
        return True
    if "not" in y and "not" not in x and [w for w in y if w != "not"] == x:
        return True
    if len(x) == len(y):
        differences = [(u, v) for u, v in zip(x, y) if u != v]
        return len(differences) == 1 and all(w.isdigit() for w in differences[0])
    return False


def check(reference: str, answer: str) -> list[dict[str, str | None]]:
    """Return a verdict and closest reference sentence for each answer sentence."""
    refs = sentences(reference)
    results = []
    for claim in sentences(answer):
        exact = next((r for r in refs if words(r) == words(claim)), None)
        conflict = next((r for r in refs if contradiction(claim, r)), None)
        if exact is not None:
            verdict, evidence = "supported", exact
        elif conflict is not None:
            verdict, evidence = "contradicted", conflict
        else:
            tokens = content_words(claim)
            candidates = [(len(tokens & content_words(r)), r) for r in refs]
            overlap, closest = max(candidates, key=lambda pair: pair[0], default=(0, None))
            # Overlap is a hint for review, never proof of support.
            if overlap >= 2:
                verdict, evidence = "partial", closest
            else:
                verdict, evidence = "unsupported", None
        results.append({"claim": claim, "verdict": verdict, "evidence": evidence})
    return results


REFERENCE = (
    "Customers can return items within 30 days. "
    "Refunds are issued to the original payment method. "
    "Shipping fees are not refundable."
)

EXAMPLES = [
    ("supported", "Customers can return items within 30 days."),
    ("unsupported", "Customers receive a free gift with every purchase."),
    ("in between", "Customers can return items within 30 days and receive free shipping."),
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("demo", help="run the three built-in examples")
    run = commands.add_parser("check", help="check two UTF-8 text files")
    run.add_argument("reference", type=Path)
    run.add_argument("answer", type=Path)
    args = parser.parse_args()
    if args.command == "demo":
        output = [{"case": name, "results": check(REFERENCE, answer)}
                  for name, answer in EXAMPLES]
    else:
        try:
            output = check(args.reference.read_text(encoding="utf-8"),
                           args.answer.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            parser.error(str(exc))
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
