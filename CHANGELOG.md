# Changelog

## [Unreleased]

- 2026-12-14 [R] Renamed the README section "Two authors, never blended" to
  "Separated voices, never blended" and said that contributors with a
  writing-voice row may add passages, as VOICES.md and CONTRIBUTORS.md already
  say. Added the Python requirement, a pointer to tools/comedy-gold, and its
  test command to the README.
- 2026-12-14 [R] Corrected the Comedy Gold tool pages: the miner and the
  smelter are two windows, `Miner.exe` is built by `Build Miner.bat` and is not
  in the repository, the Novel Vault is an external program that is not
  included, the candidate template needs a real source_id and state, a visible
  source date is required, and the pictures page has three pictures.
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
