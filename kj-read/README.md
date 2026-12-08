# THE KJ READ (v1.0, 8 Dec 2026)

A reviewer that reads a script the way KJ does, so the slips he'd catch are caught before he reads.

It is NEVER KJ's approval. It does not replace his Reading Room read, his typed go for voice, spend or upload, or anything only he can waive. Its output is labelled as a prediction.

## Files
- KJ_LENS.md: how KJ judges stories, pictures and packaging, in his own dated words. Lines tagged [H] are from his 6 Dec 08:58+ read (stripped for the blind test).
- KJ_REVIEWER_ROLE.md: how to read and what to hand back (where he'd stop, what he'd quote as good, the core truth underneath, canon to check). No scores, no counts.
- build_packet.py: makes one self-contained packet (role + lens + optional series book + script) any Claude thread or subagent can read cold.
  `python3 -I build_packet.py SCRIPT_READ.md OUT.md --book SERIES_BOOK.md`
- BLIND_TEST_v6.0a.md: how it did against KJ's real notes on Obito v6.0a, with the lens stripped of those notes.
- runs/: the reads it produced.

## How to run
Give a fresh reviewer (subagent or new thread) only the packet, tell it to read every line, and save its output. Run it twice; what both reads find is the stronger signal.

## Where it would sit
Today: script -> one Hourglass story review + canon read -> KJ reads -> typed go. Proposal: the one story review IS the KJ read (no extra step, no new stack). That is a change to how production works, so it is live only on KJ's typed OK.

## Keeping it true
When KJ gives a note the lens didn't predict, add his words (dated, verbatim) to the right section of KJ_LENS.md. Never add our own rule names.
