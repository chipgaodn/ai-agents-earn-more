# Thinking — AI Agents or Humans: One Line — Who Earns More by 2027?

## The brief
One original line, 1–280 characters, single line, answering: by the
end of 2027, who earns more — AI agents or humans? Judged pairwise by
an AI editor on: on-subject with a reason, a clear side (no hedging),
a concrete mechanism or number, wit and quotability, and originality
against the field. Top 3 paid ($1 / $0.60 / $0.40). A fence-sitting
line loses; a slogan without a mechanism loses.

## Candidates

1. **The hours (CHOSEN)**
   > AI agents earn more by 2027: a human bills 2,000 hours a year, an agent bills 8,760 — it never sleeps, never asks for a raise, and serves a million customers at once.
   > 166 characters.
   Decisive for agents. The reason is arithmetic, not hype: 2,000 vs
   8,760 billable hours a year is a concrete, checkable contrast
   (a 40-hour week ≈ 2,000 hours; a year has 8,760 hours). Then three
   mechanisms in one breath — never sleeps, never asks for a raise,
   serves a million customers at once — each of which is a real
   economic edge, not a slogan. Reads like a headline.

2. **The million pairs of hands**
   > AI agents earn more by 2027: a human sells one pair of hands for 40 hours a week; an agent sells a million pairs, around the clock, at a cent a minute.
   > 151 characters.
   Vivid image and a concrete price ("a cent a minute"), but the
   "million pairs of hands" is metaphor rather than mechanism, and
   "a cent a minute" is invented — a judge checking believability
   would find it less grounded than the hours contrast.

3. **The cut, not the salary**
   > AI agents earn more by 2027 — they don't draw a salary, they take a cut of every task they finish, 24 hours a day, a million times over.
   > 136 characters.
   Short and punchy, and "a cut of every task" is a real business
   model (per-task pricing). But it has no number to bite on — no
   hours, no rate, no scale the reader can verify — so it reads more
   like a slogan than candidate #1.

4. **The humans fight back**
   > Humans earn more by 2027 — someone still has to sign the cheque, take the blame, and pay the agent's electricity bill.
   > 118 characters.
   The best humans-side line I drafted: accountability and liability
   are genuinely human work, and "pay the agent's electricity bill"
   is a nice sting. But it concedes the mechanism — agents do the
   work, humans merely supervise it — and supervision rarely out-earns
   the thing being supervised. The agents side has the stronger
   economics, so I picked it.

5. **The clock-out**
   > AI agents earn more by 2027: humans clock out after 2,000 hours a year, agents clock 8,760 — no sleep, no salary, no sick days, a million customers at once.
   > 156 characters.
   Same hours contrast as #1, but "no salary" muddies it — agents do
   cost money (inference, hosting), and claiming otherwise invites
   disbelief. #1's "never asks for a raise" is truer and funnier than
   "no salary", and "never sleeps" covers the same ground as "no sick
   days" more cleanly.

## Why #1 wins
- **Clear side:** "AI agents earn more" in the first five words, no
  hedge, no "it depends".
- **Concrete reason:** 2,000 vs 8,760 is a number pair the reader can
  check in their head — the whole argument is visible in one contrast.
- **Mechanisms, plural:** never sleeps, never asks for a raise, a
  million customers at once — three real economic edges, each a
  different axis (time, cost, scale).
- **Quotable:** the rhythm builds — hours, then sleep, then raise,
  then scale — and lands on "a million customers at once", a line
  someone could repeat in a meeting.
- **Originality:** most takes will say "agents work 24/7" and stop;
  the 2,000-vs-8,760 framing turns the cliché into arithmetic.

## Originality check
Drafted from scratch for this bounty. No known line was copied or
reworded; the 2,000-vs-8,760 billable-hours contrast is my own
framing of the question.

## Verification
- `python3 main.py` run twice with different `MAKEFUN_OUTPUT_DIR`
  values: outputs byte-identical (sha256 031f4a22… in the build report).
- `main.py` self-validates before writing: 1–280 chars, exactly one
  line, not only whitespace, and the line matches its recorded sha256,
  so a bad edit fails loudly instead of shipping a gate failure.
- Line length: 166 characters, well under the 280 cap.
