# Changelog

## Unreleased

- 2026-12-28: The validator now sees real GitHub, Anthropic, OpenAI, Stripe, Slack,
  npm and Google key shapes. It looked for a hyphen where GitHub uses an
  underscore, so a pasted key passed. Linux home folders now count as private paths.
- 2026-12-28: Text beside a comment in a reserved slot now fails. A voice marker
  that is malformed or not registered now ends the passage above it, so its words
  are not counted under another name. Accented Latin names can be registered.
  Links to folders and broken links are reported too.
- 2026-12-16: Took the Comedy Gold tools and the Comedy Gold selection tray
  (COMEDY-GOLD-2026-09-09.md) off main. An auto-save had published them on 22
  Nov without the human selection PUBLICATION-BOUNDARY.md asks for, so
  `python validate.py` failed. They remain in git history. The validator now
  also allows PROOF.idm and its LeadKit test, kept in every Justichuu repo.
- 2026-12-16: CI tests on Python 3.10, 3.12 and 3.14. GitHub's Ubuntu 26.04
  runners no longer offer 3.8 or 3.9, so those jobs failed before running.
- Opened Dramedy, Andromedy, and Ironic humor as voice-separated chapters in
  the same Markdown page format as the ego chapter: selected lines stay in
  Justichuu's voice, citations and the 17-second reply stay in AI voice.
  Book draft 0.1.2.
- Added the ego chapter with separated voices, labeled AI passages, and five
  slots reserved for Justichuu to write himself.
- Added the voice separation rule in VOICES.md: one named voice per passage, no
  blended paragraphs, and no machine drafting inside a human slot.
- Extended the validator to enforce voice separation and to report a voice
  ledger through `python validate.py --voices`. Review also closed two
  bypasses: an unclosed fence no longer hides later voice checks, and a
  chapter that declares separated voices anywhere must place the declaration
  first. Cache directories are no longer treated as public files.
- Added the agreeable-mirror AI editorial line to Comedy Gold, selected with
  this merge.
- Recorded in contribution rules that a Justichuu passage is corrected in
  review rather than edited in place.
- Proposed the title "The Pursuit of Happiness over Hubris" and updated the
  canonical title check to match. The repository name is unchanged.
- Linked the ego chapter to the argubot repository as a working demonstration
  that fairness can be structural, with a fifth reserved slot for Justichuu and
  a note that running code is not proof that a rule is correct.

## 0.1.0, 2026-08-27

- Opened the living public draft.
- Published the author-selected title, thesis, and first personal-success
  fragment.
- Created the Comedy Gold section and labeled its first AI editorial line.
- Added the owner-selected creator boss-fight line from pull request #1 to
  Comedy Gold.
- Added the author-selected doctor-trip threat-model line to Comedy Gold.
- Added accessibility, publication, licensing, payment, contribution, and
  security boundaries.
- Opened reviewed pull-request proposals with volunteer, paid-terms-required,
  and discussion-only modes.
- Named ChuuPayMe and Stripe as optional payment rails without claiming that
  contributor payout automation exists.
- Recorded the corrected day-one publication incident without repeating the
  exposed identity.
- Added a dependency-free public-tree validator.
- Recorded verified deletion of the first remote and closure of its temporary
  deletion permission.
- Added the gate rule: narrow purpose, named exit, close step, and verified
  closed state.
- Reopened the sanitized repository from a verified clean root commit.
