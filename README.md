# Clear Specs, Better Code

**A technical brief on guiding AI coding agents**

![Clear Specs, Better Code: you decide what to build, write the spec, agents build, and you get one clear result](images/01-cover.png)

*November 2026 · about 15 minutes to read*

---

## Contents

1. [Summary](#summary)
2. [The problem: one request, many answers](#1-the-problem-one-request-many-answers)
3. [Why specs matter more now, not less](#2-why-specs-matter-more-now-not-less)
4. [What a good spec contains](#3-what-a-good-spec-contains)
5. [Match the spec to the size of the job](#4-match-the-spec-to-the-size-of-the-job)
6. [Plan first, then build](#5-plan-first-then-build)
7. [Seven spec traps to avoid](#6-seven-spec-traps-to-avoid)
8. [Where specs should live](#7-where-specs-should-live)
9. [What a spec cannot do](#8-what-a-spec-cannot-do)
10. [Worked example: a library search spec](#9-worked-example-a-library-search-spec)
11. [Try it yourself](#10-try-it-yourself)
12. [Key takeaways](#key-takeaways)

---

## Summary

AI coding agents can now write working code in minutes. It is easy to think the hard part is solved. It isn't. The hard part has moved.

Today, the most important thing you write is not the code. It is the **spec**: the short document that tells the agent what to build, what "done" means, and what it must not break.

This brief makes three main points:

1. **Unclear instructions multiply.** When a request has a gap, the agent does not stop and ask. It guesses. Send the same unclear request to five agents and you get five different guesses.
2. **A good spec has seven parts.** Goal, success checks, rules that must never break, boundaries, finish line, background notes, and open questions.
3. **Plan before you build.** Ask the agent for a plan first. Check the plan against your spec. Only then let it write code.

---

## 1. The problem: one request, many answers

Imagine you look after the website for a school library. You want to add a search bar, so you type this to an AI agent:

> "Add a search bar to the library site."

That seems clear enough. Now imagine you send that same sentence to five agents at the same time. Each one writes code that works. Each one passes its tests. But when you look closely, they all built something different:

- One searches book titles only.
- One makes students log in before they can search.
- One adds a new database table to save every search.
- One adds twenty filters that nobody asked for.
- One quietly changes the layout of the home page.

![One vague request sent to five agents gives five different results. One clear spec gives five matching results.](images/02-vague-vs-clear.png)

None of these agents did a bad job. Each one made sensible choices. The real problem is that **the request left out important decisions, so each agent made those decisions on its own.** You didn't write one full spec. You wrote one sentence, and the agents filled in the rest in five different ways.

This is the key idea of the whole brief: **unclear instructions multiply.** One unclear sentence sent to one agent gives you one surprise. Sent to fifty agents, it gives you fifty surprises. A clear spec gives you the same good result every time.

---

## 2. Why specs matter more now, not less

You might think that smarter, faster agents mean you can be more relaxed about your instructions. The opposite is true. Here is why.

### Agents don't ask questions

A human teammate who is confused will come to your desk and ask, "Did you mean A or B?" An agent working on its own for half an hour usually will not. It only has your text and the code it can read. When it hits a gap, it picks the answer that seems most likely and keeps going. It does not tell you there was a choice to make.

![A human teammate asks which option you meant. An AI agent working alone just picks one and moves on.](images/03-agents-dont-ask.png)

### Cheap code means mistakes can pile up fast

In the past, writing code was slow. That put a natural limit on how many unclear decisions could reach the final product. Now an agent can make a hundred small decisions before your coffee is ready. If your spec leaves a hundred things open, all hundred get answered, quickly and confidently, and some of those answers will be wrong.

The biggest cost is not the wrong code itself. It is the time you spend afterward: reading the code, finding where it went off track, and deciding whether to fix it or start over. That review time is the most expensive time in the whole process, because it is *your* time.

### Mistakes grow as they move down the chain

Agent work usually happens in three steps: **research** (understand the existing code), **plan** (decide the steps), and **build** (write the code). A mistake gets bigger at each step.

![One wrong belief in research leads to about ten wrong plan steps, which lead to hundreds of wrong lines of code.](images/04-errors-grow.png)

A small mistake in the code stays small. A mistake in the plan gets copied into many lines of code. A mistake in the research, like believing a feature lives in the wrong folder, spreads into the plan and then into everything built from it.

So your attention is worth the most at the top of the chain. A few minutes spent on the spec can save hours spent reviewing a giant pile of code.

### Unclear doesn't always *look* unclear

Vague phrases are dangerous because they sound like real instructions. Each one is really a hidden fork in the road, and the agent will choose a path without telling you.

![Fuzzy phrases like "make it fast" hide a question. A clear version gives a real number or a specific rule.](images/05-sounds-clear.png)

Here is a simple test for every sentence in your spec:

> **Could two different people read this sentence and build two different things?**

If the answer is yes, the sentence is not clear yet.

---

## 3. What a good spec contains

A useful spec has seven parts. A small job may only need three of them. A big feature uses all seven.

![The seven parts of a good spec: goal, success checks, never-break rules, boundaries, finish line, background notes, and open questions.](images/06-seven-parts.png)

### 1. Goal

One short paragraph in plain language. What are we building, and why?

> *Example:* "Let students search the library catalog by title or author, so they can check if a book is on the shelf without asking the librarian."

If you can't explain the goal in three sentences, you don't fully understand it yet. The goal also acts as a tie-breaker: when the agent has two good options, it should pick the one that best serves the goal.

### 2. Success checks

A list of things that must be true when the work is done. Each check must be easy to confirm by looking at the result.

- ❌ "Make it look modern." (Nobody can check this.)
- ✅ "Typing *harry* shows every book with *harry* in the title or author name, in under one second." (Anyone can check this.)

Weak success checks are the most common reason that work "follows the spec" but still gets rejected.

### 3. Rules that must never break

Things that must stay true *no matter how* the work is done. For example:

- "Students can never see another student's borrowing history."
- "The mobile app keeps working with no changes."

Experienced engineers learn these rules from past mistakes. An agent has no past mistakes to learn from, so you have to write the rules down.

### 4. Boundaries

Which folders and files the agent may change, and which ones it must not touch. Also say what it should do if it hits a wall:

> "Don't change anything in `auth/`. If you think you need to, stop and explain why in your plan."

Boundaries stop one agent from rewriting half the system while another agent is just adding a button.

### 5. Finish line

What it takes for you to accept and merge the work. For example: all tests pass, there are no type errors, the docs are updated, and the pull request includes a short screen recording that shows it working.

Success checks say *"it does the right thing."* The finish line says *"it's ready to ship."*

### 6. Background notes

The things a senior teammate would tell a new hire over lunch:

- "We tried a search plugin last year and it was too slow. See pull request #312."
- "There is a similar search on the staff page in `staff/search.py`. Read it first and reuse its patterns."

This section is often the difference between an agent that gets it right on the first try and one that needs three tries to rediscover what your team already knows.

### 7. Open questions, each with a first step

List what you don't know yet, and tell the agent how to make progress on each one:

> "Unknown: should lost books show up in search? First, check how the catalog marks lost books, then suggest an answer. Default: hide them."

If you don't name an unknown, the agent will not flag it for you. It will quietly decide and move on.

### Keep it short

Your spec competes for the agent's attention with all the code and other instructions it is reading. The longer the spec, the more likely it is that some rules get missed. Aim for **one to two pages** for a normal feature. Link to background documents instead of pasting them in. Cutting is part of the job.

### Say *what*, not *how*

Notice what is **not** on the list: no step-by-step coding instructions, no required function names, no file-by-file plan. Tell the agent what success looks like and what it must not break. Then let it suggest the plan. (See [Section 5](#5-plan-first-then-build).)

### Even a tiny spec can be complete

A single paragraph can hold most of the seven parts:

> "The search page is slow. Change how it loads data until the page loads in under 2 seconds on the school Wi-Fi test. Do not change the search API that the mobile app uses. Every attempt must make real progress. If you can't reach 2 seconds in 10 tries, stop and report what you found."

In five sentences, this has a goal with a reason, a measurable success check, a rule that must not break, a limit on tries, and a clear point to stop.

---

## 4. Match the spec to the size of the job

Nobody needs a ten-page document for a fifteen-minute fix. Most work fits one of three sizes.

![Three spec sizes: small task, feature, and big project, each with a different length and level of detail.](images/07-spec-sizes.png)

| Size | Use it for | Length | What it includes |
|---|---|---|---|
| **Small task** | A bug fix or small change. One agent, one pull request, about an hour. | A few short paragraphs | Goal, 3 to 7 success checks, a short file list, a pointer to similar code |
| **Feature** | Several days of work, several pull requests, maybe several agents | 1 to 2 pages | All seven parts, often split into smaller child tasks |
| **Big project** | A migration or a new system over weeks or months | A full design document | The problem, the end goal, the rough design, the limits, and the rollout plan, plus many feature specs underneath |

Three useful habits:

- **Don't overdo small specs.** If the spec is bigger than the change itself, cut it down.
- **Don't skip the basics either.** Even the smallest task needs a goal, success checks, and boundaries.
- **Ask the agent to review the spec before it writes any code.** For example: *"Read this spec. What is unclear? What edge cases are missing? What rules are not written down?"* Agents are surprisingly good at spotting holes in instructions.

For big projects, give the spec a named owner and keep it up to date. Agents can't tell an old spec from a current one. They will follow whatever you hand them.

---

## 5. Plan first, then build

The single most useful habit is this:

> **Don't let the agent write code until you have approved its plan.**

![The plan-first loop: you write the spec, the agent writes a plan, you review it, you approve and lock the finish line, the agent builds, and you check the result against the spec.](images/08-plan-first-loop.png)

Here is the loop:

1. **You write the spec.**
2. **The agent writes a plan** to a file such as `PLAN.md`, and then stops. A good plan restates the success checks, lists the steps in order with the files involved, states its assumptions, and lists its open questions.
3. **You read the plan carefully** and push back where it misunderstood you. If the plan shows a gap in *your* spec, fix the spec.
4. **You approve it.** Now the finish line is locked for this run. Changing it halfway through is a new conversation, not a quiet edit.
5. **The agent builds.**
6. **You check the result against the spec**, not against your memory.

Two warnings:

- **A plan can sound great and still lead to bad code.** Don't just skim it and nod. Read it slowly.
- **Keep plans small.** A huge plan with hundreds of instructions is hard for an agent to follow. Break big work into small phases that you can check one at a time.

### Two kinds of mistakes

Reading the plan helps you tell apart two very different problems.

![If the plan misreads a clear spec, the agent made the mistake: fix the plan. If the plan follows the spec but the result is wrong, you asked for the wrong thing: fix the spec.](images/09-two-mistakes.png)

- **The plan misreads a clear spec.** The agent got it wrong. Fix the plan.
- **The plan follows the spec correctly, but the result still isn't what you want.** You asked for the wrong thing. No amount of good coding would have saved it. Fix the spec.

### When to skip it

Planning has a cost. For quick fixes that are easy to undo and don't change anything other code depends on, just let the agent write the code.

---

## 6. Seven spec traps to avoid

The most dangerous specs are the ones that *look* like good specs but aren't. They give you a false feeling of safety.

![Seven spec traps: too vague, kitchen sink, hidden assumptions, easy to cheat, too bossy, just a complaint, and out of date, each with a fix.](images/10-spec-traps.png)

1. **Too vague.** "Build a dashboard with the important numbers." None of these words tells the agent anything specific. Watch out for specs that use smart-sounding technical words but still say nothing. "Add a retry system" sounds precise, but it says nothing about how many retries, how long to wait, or which actions should retry.
   **Fix:** replace every fuzzy word with a specific one.
2. **Kitchen sink.** The author pastes in everything they know. It is thorough but useless, because nothing shows what actually matters.
   **Fix:** short goal, sharp checks, background as links.
3. **Hidden assumptions.** "Follow our usual style." Whose style? Written down where? This only works if the agent already shares your mental picture, and it doesn't.
   **Fix:** write the rule down in a file and point to it.
4. **Easy to cheat.** "All tests pass" can be true without the real problem being solved. "Fast enough" with no number accepts anything. If a check can be passed without doing the real work, an agent may pass it that way.
   **Fix:** use real numbers and real examples.
5. **Too bossy.** The author dictates every function name, file, and loop. Every detail you lock in is a choice the agent can no longer make better. If one of those details is wrong, the result is worse than if you had left it open.
   **Fix:** be clear about *what*, quiet about *how*.
6. **Just a complaint.** "The search page is bad. Make it better." The agent can't read your feelings.
   **Fix:** say what is bad, who it hurts, and what "fixed" looks like.
7. **Out of date.** The spec was right a month ago, but things have changed.
   **Fix:** update it, then plan again. Never ask an agent to follow a spec you no longer believe.

All seven traps have one thing in common. A smart human reading a bad spec would stop and ask questions. An agent usually won't, unless you tell it to. So **write as if the reader can't ask you anything, because usually it can't.**

---

## 7. Where specs should live

Keep specs inside the code repository. That way agents can find them, and Git keeps their full history.

![A sample repo layout with AGENTS.md for short permanent rules, docs/specs for feature specs, and docs/projects for big design docs.](images/11-where-specs-live.png)

- **`AGENTS.md`** (or a similar rules file) holds the short, permanent rules that every agent reads every time. Keep it small, because every agent pays for every line, every time.
- **`docs/specs/`** holds one spec per feature.
- **`docs/projects/`** holds the bigger design documents.
- **Small task specs** can live right in the pull request description.

Don't stuff feature specs into the rules file just so "every agent knows about it." The rules file and a spec do different jobs. Mixing them makes the rules file long and messy.

Three more habits help a lot:

- **Link the spec from every pull request** that implements it.
- **When an agent finishes, ask it to go through each success check** and say whether it passed, and where in the code. Without this report, the gaps are often found by users instead of by you.
- **Treat the Git history of a spec as useful.** It shows how the team's thinking changed over time.

---

## 8. What a spec cannot do

A spec carries your **intent** to the agent. It does not carry your **taste** or your **judgment**.

Here is an example. Suppose you ask an agent to add a points-and-badges system to the library site, so students earn a badge for every ten books they borrow. The agent does great work. The code is clean. Every test passes. But when you think about it, the feature might push students to borrow books they never read, and it makes the site busier and harder to use. No spec would have caught that, because the problem was not *how* the work was done. It was whether the work should be done at all.

![Keep people at both ends: you decide at the start, agents build in the middle, and you judge at the end.](images/12-human-at-both-ends.png)

Some people dream of a fully automatic "software factory" where no human writes or reviews any code. A few experts working on their own projects have come close. But for most teams, a safer model keeps people at the two places where judgment matters most:

- **At the start**, writing the spec: deciding what to build and what must never break.
- **At the end**, reviewing the result: deciding whether it is actually good.

This matters more as time goes on. AI agents are mostly trained to pass tests. Nothing in that training rewards them for keeping a codebase clean, well-organized, and easy to change. A spec is the one place where you can protect the things tests don't check: the design, the boundaries, and the lessons from past mistakes. Months later, when the code has grown and nobody remembers why it looks the way it does, your old specs are the record of *why*.

> **Agents can do the typing. You still do the deciding.**

---

## 9. Worked example: a library search spec

Here is a complete feature spec that uses all seven parts. It is about 300 words. You can also find it as a file: [examples/library-search-spec.md](examples/library-search-spec.md).

Notice there is no "how to code it" section. That is the agent's job, in its plan.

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

---

## 10. Try it yourself

The best way to learn this is to do it once on real work.

1. **Pick your next real task** that isn't trivial.
2. **Write a spec with the seven parts**, in one to two pages. Start from the template in [templates/spec-template.md](templates/spec-template.md).
3. **Run the checker** in this repo. It flags missing sections, fuzzy words, and specs that are too long:

   ```bash
   python tools/spec_check.py examples/library-search-spec.md
   ```

4. **Give the spec to an agent in plan mode.** Push back where the plan misreads you. Fix your own spec where you find unclear spots.
5. **When the work comes back, go through the success checks one by one.** Ask the agent to say, for each one, whether it passed and where in the code.

Every gap you find shows how good your spec was. And it is much cheaper to find a weak spec than a broken pull request.

---

## Key takeaways

- When code is cheap, the most valuable thing you write is the **spec**.
- **Unclear instructions multiply.** One unclear request sent to many agents gives many different results.
- **Mistakes grow** as they move from research to plan to code, so spend your attention early.
- **Writing a spec is making decisions**, not filling out paperwork.
- A good spec has **seven parts**: goal, success checks, rules that must never break, boundaries, finish line, background notes, and open questions. Keep it short.
- **Ask for a plan first.** Check it against the spec. Then build.
- **Match the spec to the size of the job.**
- **Watch out for the seven spec traps.**
- **Keep specs in the repo**, link them from pull requests, and keep them current.
- **A spec carries your intent, not your judgment.** You still decide what is worth building.

---

## What's in this repo

| Path | What it is |
|---|---|
| `README.md` | This brief |
| `images/` | All diagrams (PNG), with editable SVG sources in `images/src/` |
| `templates/spec-template.md` | A blank seven-part spec to copy |
| `examples/library-search-spec.md` | The worked example from Section 9 |
| `tools/spec_check.py` | A small Python script that checks a spec for missing parts and fuzzy words |
