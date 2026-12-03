# Review checklist for the playground PRs

This repository hosts small pull requests that exercise intentflow's review
surface. Use this checklist when you open one of the scenario PRs and want a
repeatable path through the UI.

## Before reading

- Confirm the PR base is `main` and the branch is the scenario branch.
- Read the PR body first. It names the files and the UI behavior under test.
- Check the file count and the addition/deletion totals in the header.
- Note whether the PR changes code, documentation, or both.

## While reading

- [ ] Open the file tree and switch between at least two files.
- [ ] Collapse one file, then expand it. The scroll position should stay put.
- [ ] Use next/previous hunk navigation from the first file to the last.
- [ ] Mark one file as viewed, then use the batch action for the rest.
- [ ] Open a long file and scroll to its middle without waiting for every line.
- [ ] Jump to the last file and back to the first file.
- [ ] Reload the page. Check that viewed state and draft comments survive.

## Comment placement

- Put one comment on an added line.
- Put one comment on a deleted line when the PR has a deletion.
- Put one comment on a context line.
- Reply in an existing thread when the PR already has one.
- Add a comment from the file tree's file-level entry, not a line.

## Before submitting a review

- Confirm every comment appears under the intended file and line.
- Check that the review decision matches the comment text.
- Submit once, then reload and verify the comments are still attached.
- If the submit fails, copy the error text into the PR discussion.

## What to record

Write down the browser, viewport size, PR number, and the step that failed.
A short reproduction is more useful than a screenshot with no context.
