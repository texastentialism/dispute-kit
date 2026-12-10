# dispute-kit

> Read your letter the way the other side will, before you send it.

A [Claude Code](https://claude.com/claude-code) plugin for consumer disputes. One skill works a
warranty, refund, recall, or goodwill claim from proof of purchase to a sendable letter. One agent
reviews any dispute letter as the counterparty's desk would read it: it flags lines that could
cost you money, predicts the cheapest reply they can send while staying inside the rules, and
sorts every ask by how easily they can grant, stall, or refuse it.

## What's Inside

- **`skills/consumer-claim/`**: a six-step claim workflow. Find proof of purchase in your own
  records, read the actual warranty terms, choose between an entitlement letter (in warranty) and
  a goodwill letter (out of warranty), draft it, track follow-ups, and escalate one rung at a time.
  It reports "not found" and "not checked" separately, so a missing search never reads as a clean
  result.
- **`agents/counterparty-desk.md`**: the adversarial pre-send reviewer. Works for any counterparty:
  insurer, landlord, retailer, airline, contractor, bank. Output: DANGER lines first, the
  predicted reply with response-mode probabilities, a per-ask table, surgical edits, a list of
  what to hold in reserve, and everything it could not verify. It is read-only and never edits
  your draft.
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
4. After each reply, update the profile's "Observed Habits" section. The reviews get sharper as
   the record grows.

To see what a review looks like first, read `examples/deposit-dispute/review.md`.

## Limits

This kit drafts and reviews letters. It isn't legal advice, and it doesn't know the law where you
live unless you or a primary source tell it. It marks every legal rule it couldn't verify. Before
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

## How It Was Built

Built with Claude Code.

## License

[MIT](LICENSE)
