# Comment etiquette for test reviews

The scenario PRs are here so reviewers can click around without worrying about
production code. Clear comments still matter: they make the test results easy
to compare between runs.

## Use a short prefix

- `blocker:` the change cannot ship as written.
- `question:` the intent is unclear; ask before suggesting a rewrite.
- `nit:` a small style or naming issue; do not block on it.
- `praise:` something that made the change easier to review.
- `test:` a note about the scenario itself, not the product.

Prefixes are not a replacement for a clear sentence. Write the observation,
then the requested action.

## Keep one topic per thread

A thread should answer one question. If a reply opens a second topic, start a
new thread on the relevant line. This keeps resolved state meaningful and makes
the next/previous navigation predictable.

## Make the action explicit

Weak: "This part is confusing."

Better: "question: should `load_settings` read `PLAYGROUND_FEATURE_FLAGS`
before or after the port? The current order makes the test setup depend on the
environment."

## Quote only what is needed

One or two lines of context are enough. The diff already shows the surrounding
code. Long quotes push the actual question off the screen.

## Resolve, do not disappear

When a thread is addressed, reply with the commit or the reason, then resolve
it. Do not delete a thread just because the line moved. A moved thread is useful
evidence that intentflow kept the anchor.

## Review decisions

- `Comment` leaves the decision open.
- `Approve` means the scenario passed and no blocker remains.
- `Request changes` means at least one `blocker:` thread is open.

Use the decision that matches the comments. A review with only `nit:` threads
should not request changes.
