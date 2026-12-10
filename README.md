# dispute-kit

> A Claude Code plugin that works a warranty, refund, or goodwill claim into a letter, then reviews the letter as the company's claims staff would read it.

## What's Inside

- **`skills/consumer-claim/`**: a six-step claim workflow. Find proof of purchase in your own
  records, read the actual warranty terms, choose between an entitlement letter (in warranty) and
  a goodwill letter (out of warranty), draft it, track follow-ups, and escalate one rung at a time.
  It reports "not found" and "not checked" separately, so you can tell a search that found nothing
  from one that never ran.
- **`agents/counterparty-desk.md`**: a reviewer to run before you send. It flags lines that could
  cost you money, predicts the cheapest reply the other side can send while staying inside the
  rules, and sorts every ask by how easily they can grant, stall, or refuse it. Works for any counterparty:
  insurer, landlord, retailer, airline, contractor, bank. Output: DANGER lines first, the
  predicted reply with response-mode probabilities, a per-ask table, suggested edits, a list of
  what to hold in reserve, and everything it could not verify. It doesn't edit your draft.
- **`templates/counterparty-profile.md`**: the intake form the agent reads: who you're dealing
  with and what they're measured on, where your records are, the rules that govern the dispute,
  and the counterparty's habits from past letters.
- **`examples/deposit-dispute/`**: an invented security-deposit dispute: a filled-in profile, a
  draft letter with planted mistakes, and the review the agent's protocol produces for it.

## Install

As a plugin, from inside Claude Code:

```
/plugin marketplace add texastentialism/dispute-kit
/plugin install dispute-kit@dispute-kit
```

Or from your shell:

```bash
claude plugin marketplace add texastentialism/dispute-kit
claude plugin install dispute-kit@dispute-kit
```

To copy single pieces instead, clone the repo and copy what you want:

```bash
git clone https://github.com/texastentialism/dispute-kit.git
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r dispute-kit/skills/consumer-claim ~/.claude/skills/
cp dispute-kit/agents/counterparty-desk.md ~/.claude/agents/
```

A copied agent can't find the bundled profile template, so it asks you the intake questions
directly. Copy `templates/counterparty-profile.md` next to your drafts if you'd rather fill it in.

## Usage

Start a claim by describing the problem:

- "My blender's motor died at 14 months. Is it still covered?"
- "Help me get a refund for a jacket that arrived with a broken zipper."
- "They denied my warranty claim. What now?"

Review a letter before you send it:

1. Copy `templates/counterparty-profile.md` into the folder with your drafts and fill it in.
   Write "unknown" where you don't know something.
2. Ask Claude to "run counterparty-desk on draft-letter.md." Installed as a plugin, the agent is
   `dispute-kit:counterparty-desk`, and you can call it directly with
   `@agent-dispute-kit:counterparty-desk`.
3. Apply the [must-fix] edits, decide on the [consider] ones, and keep the reserve list for the
   next round.
4. After each reply, update the profile's "Observed Habits" section. Later reviews use those habits
   to predict the reply.

To see what a review looks like first, read `examples/deposit-dispute/review.md`.

## Limits

This kit drafts and reviews letters and isn't legal advice. It knows the law where you live only
from what you or a primary source tell it, and it marks every legal rule it couldn't verify. Before
you file in court, sign a release, or rely on a statutory deadline, check the rule for your
jurisdiction.

## Tests

```bash
python3 -m unittest discover tests
```

Offline structure checks (Python 3 standard library only): the manifests agree, the agent stays
read-only, every file the agent and skill reference exists, and the example matches the template.
The unit tests also check that the marketplace entry and `plugin.json` use the same plugin name,
which `claude plugin validate .` does not catch. Run both.

## Credits

Built with Claude Code.

## License

[MIT](LICENSE)
