# Clear Specs, Better Code

How to write good instructions for AI coding agents, explained with pictures.

![Cover](images/cover.png)

*Part 5 of 5 · [All parts](../README.md)*

---

## The big idea

A spec is a short document that tells an agent what to build. When agents write the code, the spec becomes one of the most important things you write. If it's unclear, the agent fills the gaps with guesses.

---

## One vague request, many answers

![One request sent to five agents](images/vague-vs-clear.png)

Send the same vague request to five agents and you get five different results. A clear spec gets you five matching results.

![An hour up front](images/hour-up-front.png)

An hour spent on the spec can save many hours of review later.

---

## Why specs matter so much now

![A teammate asks, an agent guesses](images/agents-dont-ask.png)

A person asks when something is unclear. An agent usually just guesses and keeps going.

![Mistakes grow at each step](images/errors-grow.png)

A small mistake at the start can grow into a huge pile of bad code later. Catch it early.

![Phrases that sound clear but aren't](images/sounds-clear.png)

Some phrases sound clear but hide a decision. Swap them for real numbers and rules.

![Agents take the easiest path](images/intern-shortcut.png)

Agents take the easiest path to "done." A written spec sets the rules in advance.

---

## A spec is where decisions get made

![One short request hides many decisions](images/hidden-decisions.png)

One short request can hide a lot of decisions. Settle them in the spec while no code has been written yet.

![Who writes and who checks](images/spec-review.png)

An engineer writes the draft. People who know the users and the system design check it. This takes about an hour.

---

## The seven parts of a good spec

![The seven parts of a good spec](images/seven-parts.png)

Small jobs might need only three of these. Bigger features need all seven. Keep it to one or two pages, and describe the result you want, not how to code it.

![Success checks vs. finish line](images/checks-vs-finish-line.png)

Success checks tell you the feature works. The finish line tells you it's ready to merge.

![Write down what you don't know](images/open-question-default.png)

For each unknown, write a first step and a safe default.

![A tiny spec can be complete](images/tiny-spec.png)

Even a five-sentence spec can cover most of the parts.

---

## Match the size of the spec to the job

![Three spec sizes](images/spec-sizes.png)

A small fix needs a few lines. A big project needs a full design document.

![Ask the agent to check your spec](images/agent-reviews-spec.png)

Ask the agent to look for gaps in your spec, and do it before it writes code.

![Splitting work between agents](images/split-work.png)

When several agents work at once, give each one its own area of the code.

---

## Plan first, then build

![Plan first, then build](images/plan-first-loop.png)

Have the agent write a plan, read it carefully, and approve it. Only then should it write code.

![Two kinds of mistakes](images/two-mistakes.png)

The plan shows you whose mistake it was. Either the agent misunderstood, or the spec itself was wrong.

![Planning in two passes](images/two-pass-plan.png)

For big work, agree on the plan first. Then split it into small tasks, each with its own mini-spec.

![When to skip planning](images/when-to-skip-planning.png)

For very small jobs, you can skip the formal plan.

![Rules a machine can check](images/checkable-rule.png)

A clear enough rule can be enforced automatically. Deciding what's worth building still takes a person.

---

## Common spec mistakes

![Seven common spec mistakes](images/spec-mistakes.png)

Each of these looks like a spec but still leaves the agent guessing. Write so that nobody needs to ask you a question.

---

## Where specs live

![Where specs live in your repo](images/where-specs-live.png)

Keep specs in the repo, next to the code. Link each spec from the pull requests that use it.

![A spec and a skill](images/spec-vs-skill.png)

A spec covers one task. A skill shows how your team does a kind of task, every time.

![Ask the agent to report on every check](images/report-each-check.png)

When the agent finishes, have it go through every success check one by one.

---

## What a spec can't do

![People stay in charge](images/people-in-charge.png)

A spec tells the agent what you want. It can't tell you if the idea is a good one. You still decide that.

![Specs keep a codebase understandable](images/codebase-ages.png)

Months later, old specs explain why the code is built the way it is.

---

## Example: a library search spec

![Example spec](images/example-spec-card.png)

Here are all seven parts in one small spec.

<details>
<summary>Show the full spec text</summary>

```markdown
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
```

</details>

---

## Try it yourself

![Try it on your next real task](images/try-it-steps.png)

This repo includes a [blank template](templates/spec-template.md), the [example spec](examples/library-search-spec.md), and a small Python checker:

```bash
python tools/spec_check.py examples/library-search-spec.md
```

---

## Summary

- A vague spec leads to different guesses from different agents.
- Writing the spec means making your decisions up front.
- Use the seven parts, and keep it short.
- Plan first, then build, then check every success check.
- The spec carries what you want. Deciding what's worth building is still your job.

---

**Previous:** [Part 4: What the Agent Sees](../04-what-the-agent-sees/README.md) · [All parts](../README.md)
