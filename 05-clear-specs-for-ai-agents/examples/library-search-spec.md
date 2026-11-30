Status: Draft
Owner: @mortezakiadi
Last updated: 2026-11-30

## Goal
Let students search the library catalog by title or author from any page of
the library website, so they can check if a book is on the shelf without
asking the librarian.

## Success checks
- [ ] A search box appears in the top bar of every page.
- [ ] Typing at least 2 letters and pressing Enter shows every book whose
      title or author contains those letters (not case-sensitive).
- [ ] Each result shows the title, the author, and "Available" or "Checked out".
- [ ] Results appear within 1 second for the full catalog (about 20,000 books).
- [ ] A search with no matches shows "No books found" and a link to request a book.

## Rules that must never break
- Search never shows who has borrowed a book.
- The catalog API used by the mobile app returns the same response shape as before.
- Search works without logging in.

## Boundaries
- In scope: frontend/components/ and api/search/
- Out of scope: anything in auth/. If you think you need to change it,
  stop and explain why in your plan.
- Out of scope: search history, filters, and recommendations.

## Finish line
All new and existing tests pass. No type errors. The new endpoint is
documented in docs/api.md. The pull request includes a short screen
recording of a search on the test server.

## Background notes
- The staff page has a search in staff/search.py. Read it first and reuse
  its patterns.
- We tried a third-party search plugin last year. It was too slow on our
  server. See pull request #312.

## Open questions
- Should lost books appear in results? First check how the catalog marks
  lost books, then suggest an answer. Default: hide them.
- Should search also match the ISBN? Default: no, not in this version.
