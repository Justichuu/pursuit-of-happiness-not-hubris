# Changelog

## Unreleased

- Opened Dramedy, Andromedy, and Ironic humor as voice-separated chapters in
  the same Markdown page format as the ego chapter: selected lines stay in
  Justichuu's voice, citations and the 17-second reply stay in AI voice.
  Book draft 0.1.2.
- Added the irony-mark chapter with separated voices: a labeled AI essay on
  the unused reversed question mark, the shared failure to define irony, and
  the request to ghostwrite that essay in the author's name. Three slots are
  reserved for Justichuu. The machine text stays labeled and does not draft
  his replies.
- Added Justichuu's selected line to Comedy Gold, and replaced the AI hedge
  "would have been my words" with his present-tense correction that they
  already are.
- Added his next selected line, that irony is an undefinable
  function/number and he does not know which, to Comedy Gold and to a
  labeled AI section that maps both pictures and refuses to close the
  slash.
- Added "Feels undefined" as a selected fragment, and withdrew the AI claim
  that undefined was not his word. The labeled reply keeps "feels" as a
  report, not a type.
- Added "Seems legit" as a selected fragment. The labeled reply refuses to
  read the stamp as confirmation that the essay is true.
- Added "Addicted to irony" as a selected fragment. The labeled reply
  treats it as a named loop, not a habit drafted in his voice.
- Added the product-release gate: a book-page PDF may call itself a
  product only after Justichuu fills every reserved slot and changes the
  BOOK.md status line. `validate.py --release` and `build_book.py
  --release` refuse the cut until then. A draft PDF can be built for
  layout and is marked as not a product. The tooling has no final
  version. A new chapter asks him whether the book never ends.
- Redefined a product release as completed chapters. Unfinished chapters
  stay in the living draft. His selected line naming that rule is in
  Comedy Gold. `--release` now ships only chapters with no reserved slot.
- Fixed the Python 3.8 pylint failure in the book PDF builder by packing
  line style into one argument.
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
