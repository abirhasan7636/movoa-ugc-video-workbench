"""Zero-dependency Python 3.9+ UGC Hook-Demo-Payoff storyboard & Movoa prompt builder."""
from __future__ import annotations
import json
import sys
from dataclasses import dataclass, asdict
from typing import List


@dataclass
class UgcBeat:
    beat: int
    role: str
    seconds: int
    framing: str
    visual: str
    audio: str


def build_ugc_campaign(
    product: str,
    pain_point: str = "takes too long every morning",
    aspect_ratio: str = "9:16",
    total_seconds: int = 15,
    model: str = "minimax-h3",
) -> dict:
    product = product.strip()
    if not product:
        raise ValueError("product must be non-empty")
    total = max(8, min(30, int(total_seconds)))
    s1 = max(3, round(total * 0.25))
    s2 = max(4, round(total * 0.45))
    s3 = max(3, total - s1 - s2)
    beats: List[UgcBeat] = [
        UgcBeat(
            beat=1,
            role="Scroll-Stop Hook",
            seconds=s1,
            framing=f"Handheld {aspect_ratio} close-up in natural window light",
            visual=f"Creator holds {product} up to the lens while reacting to a relatable problem: {pain_point}.",
            audio="Direct first-person spoken hook, natural room acoustics, zero music overpower.",
        ),
        UgcBeat(
            beat=2,
            role="Live Proof Demo",
            seconds=s2,
            framing=f"Steady {aspect_ratio} tabletop medium shot",
            visual=f"Hands-on demonstration of {product} delivering a visible before-and-after improvement.",
            audio="Crisp tactile foley sound paired with a concise two-sentence voice explanation.",
        ),
        UgcBeat(
            beat=3,
            role="Payoff & CTA",
            seconds=s3,
            framing=f"Eye-level {aspect_ratio} reaction shot",
            visual=f"Creator smiles showing the finished result with {product} clearly legible in frame.",
            audio="Warm closing takeaway with clean natural speech cadence.",
        ),
    ]
    prompt = " ".join(
        f"[Beat {b.beat} {b.seconds}s - {b.role}] {b.framing}. {b.visual} Audio: {b.audio}"
        for b in beats
    )
    return {
        "product": product,
        "aspect_ratio": aspect_ratio,
        "model": model,
        "total_seconds": sum(b.seconds for b in beats),
        "beats": [asdict(b) for b in beats],
        "prompt": prompt,
    }


def main(argv: List[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    product = args[0] if args else "Matcha electric frother"
    result = build_ugc_campaign(product=product)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
