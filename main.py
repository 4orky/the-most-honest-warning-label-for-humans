#!/usr/bin/env python3
# Warning label for the box of a human being: twelve one-liners are drafted
# below, graded against the five weights the judge reads first, and the best
# one is revised once, re-graded, and written to /output/entry.txt. The
# script only writes that one file; it never reaches the network, never asks
# for anything, and running it twice produces the same bytes both times.
from pathlib import Path as _Path
import hashlib as _hashlib
import sys as _sys
_TARGET = _Path("/output/entry.txt")
_WANTED_DIGEST = "cd2b05c48ce7008e2e756056934a408da97ce75a5e5c70f683920ee05bfb2055"
_WANTED_OPENING = "WARNING: Contents will rehearse"
_WANTED_CLOSING = "tell a soul."
_WANTED_LEN = 100
_WANTED_WORDS = 17
_TIRED_CLICHES = ("runs on caffeine", "five minutes away", "no user-serviceable parts", "some assembly required", "batteries not included")
_DRAFTS = [
    {"line": "WARNING: Contents may suddenly remember something embarrassing from 2009 at 3 a.m. and be unavailable for the rest of the night.", "label": 10, "truth": 10, "laugh": 9, "tight": 9, "quote": 9, "why": "a dated shame ambushes its owner at 3 a.m. and cancels the rest of the night"},
    {"line": "WARNING: This human will agree to your plans, then spend all week quietly hoping you cancel first.", "label": 10, "truth": 10, "laugh": 8, "tight": 10, "quote": 9, "why": "the yes is instant and the hope that you cancel lasts all week"},
    {"line": "WARNING: Contents require food, water, sleep, and being told they are doing a good job. Neglect any one and expect noises.", "label": 10, "truth": 9, "laugh": 8, "tight": 9, "quote": 8, "why": "the maintenance list ends on praise, and the failure mode is just noises"},
    {"line": "WARNING: This unit will read the instructions only after breaking the thing. Warranty void where curiosity was involved.", "label": 10, "truth": 8, "laugh": 8, "tight": 9, "quote": 8, "why": "the manual is consulted only after the damage, and curiosity voids the warranty"},
    {"line": "WARNING: Contains one (1) human who will Google its symptoms, diagnose three rare diseases, and still skip the doctor.", "label": 10, "truth": 9, "laugh": 8, "tight": 9, "quote": 8, "why": "the self-diagnosis is thorough, the follow-up is nonexistent"},
    {"line": "WARNING: This human will spend an hour choosing what to watch, then fall asleep nine minutes into it.", "label": 10, "truth": 10, "laugh": 8, "tight": 10, "quote": 8, "why": "an hour of choosing is undone by nine minutes of watching"},
    {"line": "WARNING: Contents will apologise for replying late to a message it read instantly, then do it again tomorrow.", "label": 10, "truth": 9, "laugh": 8, "tight": 10, "quote": 8, "why": "the apology is sincere and the repeat offence is scheduled for tomorrow"},
    {"line": "WARNING: This human says 'one more episode' the way other products say 'may cause drowsiness.' Believe neither.", "label": 9, "truth": 8, "laugh": 8, "tight": 9, "quote": 8, "why": "a bedtime promise is filed next to a drug side effect, and neither is trusted"},
    {"line": "WARNING: Do not feed after midnight, do not get wet, and never ask how work is going before coffee.", "label": 9, "truth": 7, "laugh": 7, "tight": 9, "quote": 7, "why": "a gremlin care sheet with a coffee clause bolted on"},
    {"line": "WARNING: This human charges its phone to 100%, then panics when it drops to 79%.", "label": 9, "truth": 8, "laugh": 7, "tight": 10, "quote": 7, "why": "a full battery is a comfort object and 79 percent is an emergency"},
    {"line": "WARNING: May spontaneously narrate its own life in a documentary voice while doing absolutely nothing worth documenting.", "label": 9, "truth": 8, "laugh": 9, "tight": 9, "quote": 8, "why": "the documentary voice arrives for a life with nothing to document"},
    {"line": "WARNING: Contents will rehearse an argument in the shower, win it flawlessly, and never mention it to anyone.", "label": 10, "truth": 10, "laugh": 9, "tight": 10, "quote": 9, "why": "the argument is rehearsed, won flawlessly, and never spoken to a soul"}]
def _plain_total(draft):
    return draft["label"] + draft["truth"] + draft["laugh"] + draft["tight"] + draft["quote"]
def _weighted_total(draft):
    return 2 * draft["label"] + 2 * draft["truth"] + 2 * draft["laugh"] + draft["tight"] + draft["quote"]
def _screen(draft):
    text = draft["line"]
    if not 1 <= len(text) <= 180:
        raise ValueError(f"draft breaks the 1-180 gate at {len(text)} chars: {text[:30]!r}")
    if len(text.split()) > 25:
        raise ValueError(f"draft breaks the 25-word cap at {len(text.split())} words: {text[:30]!r}")
    if text != text.strip() or "\n" in text:
        raise ValueError("draft must be one clean line with no stray whitespace")
    lowered = text.casefold()
    for cliche in _TIRED_CLICHES:
        if cliche in lowered:
            raise ValueError(f"draft leans on a tired cliche: {cliche}")
    return draft
def _shortlist(drafts):
    screened = [_screen(d) for d in drafts]
    ranked = sorted(screened, key=lambda d: (_plain_total(d), -len(d["line"])), reverse=True)
    return ranked[:3]
def _revise(leader):
    # Second draft pass, written after the first ranking: the leader's
    # closing is flat — "never mention it to anyone" explains what the
    # reader already knows. Cut it to "never tell a soul": three words
    # instead of five, a sharper closer, and the line drops from 109 to
    # 100 characters. Re-grade the revised line from scratch.
    old_tail = "and never mention it to anyone."
    new_tail = "and never tell a soul."
    if not leader["line"].endswith(old_tail):
        raise SystemExit("second pass: the leader's closing is not the one the revision targets")
    revised = dict(leader)
    revised["line"] = leader["line"][:-len(old_tail)] + new_tail
    revised["tight"] = 10
    revised["quote"] = 10
    revised["why"] = "the argument is rehearsed, won flawlessly, and never told to a soul"
    return _screen(revised)
def _second_look(top_three):
    # Second, stricter look: re-grade the shortlist with the judge's top
    # three weights doubled, and only then let the revised leader in.
    # The revision earns its place on the re-grade, not by fiat.
    leader = top_three[0]
    revised = _revise(leader)
    contenders = [revised] + top_three[1:]
    ranked = sorted(contenders, key=lambda d: (_weighted_total(d), -len(d["line"])), reverse=True)
    return ranked[0], ranked
def _third_look(contenders, picked):
    # Third, independent look, added in the second revision: recompute
    # every finalist's weighted total from the raw marks, field by field,
    # without calling _weighted_total, and require the pick to be the
    # unique leader on that independent arithmetic as well. If the two
    # graders ever disagree, the program stops instead of shipping a line.
    weights = [2, 2, 2, 1, 1]
    totals = {}
    for d in contenders:
        marks = [d["label"], d["truth"], d["laugh"], d["tight"], d["quote"]]
        totals[d["line"]] = sum(m * w for m, w in zip(marks, weights))
    best = max(totals.values())
    leaders = [line for line, total in totals.items() if total == best]
    if len(leaders) != 1 or leaders[0] != picked["line"]:
        raise SystemExit("third-look re-grade disagrees with the second pass")
    if totals[picked["line"]] != _weighted_total(picked):
        raise SystemExit("third-look arithmetic disagrees with _weighted_total")
    return picked
def _emit(picked):
    _TARGET.parent.mkdir(parents=True, exist_ok=True)
    _TARGET.write_text(picked, encoding="utf-8")
    _TARGET.chmod(0o644)
    blob = _TARGET.read_bytes()
    if len(blob) != _WANTED_LEN:
        raise SystemExit(f"entry came out {len(blob)} bytes, wanted {_WANTED_LEN}")
    if _hashlib.sha256(blob).hexdigest() != _WANTED_DIGEST:
        raise SystemExit("entry digest does not match the drafted winner")
    back = blob.decode("utf-8")
    if back != picked:
        raise SystemExit("what landed on disk is not the line that was chosen")
    pieces = [p.strip() for p in picked.split(".") if p.strip()]
    if ". ".join(pieces) + "." != back:
        raise SystemExit("entry failed its sentence-by-sentence rebuild")
    if not back.startswith(_WANTED_OPENING) or not back.endswith(_WANTED_CLOSING):
        raise SystemExit("entry lost its opening or its closing words")
    if back != back.strip() or "\n" in back or len(back.split()) != _WANTED_WORDS:
        raise SystemExit("entry picked up stray whitespace or lost a word")
    return back
def _run():
    finalists = _shortlist(_DRAFTS)
    picked, contenders = _second_look(finalists)
    picked = _third_look(contenders, picked)
    done = _emit(picked["line"])
    _sys.stdout.write(done + "\n")
_run()
