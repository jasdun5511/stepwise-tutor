"""Deterministic calculus lesson shared by the CLI and ASI:One adapter."""
from fractions import Fraction
import re

def reply(message: str) -> str:
    text = message.strip().lower()
    if text == "quiz":
        return "For y = x², start at x = 1 and use h = 1/2. What is the secant slope? Reply: answer <number>."
    if text.startswith("answer "):
        try:
            answer = Fraction(text[7:].strip())
        except (ValueError, ZeroDivisionError):
            return "Reply with a number or fraction, e.g. answer 3/2."
        if answer == Fraction(5, 2):
            return "Correct! Δy = (3/2)² − 1 = 5/4, and (5/4) ÷ (1/2) = 5/2. As h moves toward zero the slope moves toward 2."
        return "Not quite. First find Δy = (1 + 1/2)² − 1. Then divide that vertical change by h = 1/2 and try again."
    m = re.fullmatch(r"h\s*=\s*([+-]?[0-9./]{1,18})", text)
    if not m:
        return ("Stepwise Tutor · Why divide Δy by h?\n"
                "At x = 1 on y = x², h is horizontal movement and Δy is vertical movement. "
                "Δy/h measures rise per unit of run. Try h=1, h=0.1, or h=-0.1, then type quiz.")
    try:
        h = Fraction(m[1])
    except (ValueError, ZeroDivisionError):
        return "Use a valid nonzero decimal or fraction, e.g. h=1/10."
    if not h:
        return "At h=0 the points coincide and Δy/h is undefined. The tangent slope is the limit from nearby nonzero h: 2."
    rise = (1+h)**2-1
    slope = rise / h
    return (f"Board: A=(1, 1), B=({1+h}, {(1+h)**2}).\n"
            f"RUN: h = {h}. RISE: Δy = (1+h)² − 1 = {rise}.\n"
            f"SECANT SLOPE: Δy/h = {rise} ÷ {h} = {slope}.\n"
            "Try h closer to zero from either side, or type quiz to check your understanding.")

if __name__ == "__main__":
    import sys
    print(reply(" ".join(sys.argv[1:])))
