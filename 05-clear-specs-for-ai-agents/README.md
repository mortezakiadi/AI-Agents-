# Clear Specs, Better Code

**A technical brief on writing good instructions for AI coding agents**

![Cover picture showing a person writing a spec, agents building from it, and one clear result](images/01-cover.png)

*November 2026 · Part 5 of the series. [Back to all parts](../README.md)*

---

## Contents

1. [Introduction](#introduction)
2. [What goes wrong with a vague request](#1-what-goes-wrong-with-a-vague-request)
3. [Why specs are so important with AI agents](#2-why-specs-are-so-important-with-ai-agents)
4. [What a good spec includes](#3-what-a-good-spec-includes)
5. [Choosing the right size of spec](#4-choosing-the-right-size-of-spec)
6. [Making a plan before writing code](#5-making-a-plan-before-writing-code)
7. [Common spec mistakes](#6-common-spec-mistakes)
8. [Where to keep specs](#7-where-to-keep-specs)
9. [What a spec cannot do](#8-what-a-spec-cannot-do)
10. [Example: a spec for a library search bar](#9-example-a-spec-for-a-library-search-bar)
11. [Trying it yourself](#10-trying-it-yourself)
12. [Conclusion](#conclusion)

---

## Introduction

AI coding agents are programs that can read a codebase, plan a change, and write the code for it with very little help from a person. Many developers now give a short task to an agent and get working code back in a few minutes. Because of this, it is easy to think that the hardest part of programming has already been solved.

In this brief, I argue that the hard part has moved somewhere else. When an agent writes the code, one of the most important things a developer writes is the spec. A spec is a short document that explains what the agent should build, how we will know when it is finished, and what it is not allowed to break. If the spec is unclear, the agent will still finish the job, but it will fill in the missing details with its own guesses.

The brief covers three main ideas. First, unclear specs cause even more problems when several agents work at the same time. Second, a good spec has seven parts, which I describe in Section 3. Third, it is safer to ask the agent for a plan and check it before any code is written.

---

## 1. What goes wrong with a vague request

Imagine that you help run the website for your school library and you want to add a search bar. You might type something like this to an agent:

> Add a search bar to the library site.

This sounds clear enough. Now imagine that you send the same sentence to five agents at once. All five would probably write code that works and passes its tests, but they would not all build the same thing. One agent might only search book titles. Another might make students log in before they can search. A third could add a new database table to save every search, a fourth could add twenty filters that nobody asked for, and the last one might change the layout of the home page while it is working.

![Diagram comparing one vague request sent to five agents, which gives five different results, with one clear spec, which gives five matching results](images/02-vague-vs-clear.png)

None of these agents did a bad job, since each of their choices makes sense on its own. The problem is that the request left many decisions open, so each agent made those decisions in its own way. If the same vague request went to fifty agents, you could end up with fifty different versions of the feature. A clear spec gives every agent the same information, so the results are much more alike and much easier to review.

---

## 2. Why specs are so important with AI agents

Some people expect that careful instructions will matter less as agents get better. From what I have read and seen, this is not the case, and there are a few reasons for it.

### Agents usually do not ask questions

When a human teammate is confused, they will usually come and ask you what you meant. An agent that works by itself for half an hour normally does not do that. It only has your written request and the code it can read. When something is missing, it picks the answer that seems most likely and keeps going, and it usually does not mention that there was a choice to make.

![Diagram showing a human teammate asking a question while an AI agent working alone just guesses](images/03-agents-dont-ask.png)

### Mistakes can pile up quickly

Before AI tools, writing code took a long time, so there was a limit to how many unclear decisions could end up in a project. An agent can make a hundred small decisions in a few minutes. If the spec leaves many things open, the agent will answer all of them with confidence, and some of those answers will be wrong.

Fixing those answers takes a lot of the developer's time. You have to read the code, find where it went in the wrong direction, and then decide whether to fix it or start again. This review is usually the most expensive part of the work, because it is time that a person has to spend.

### Mistakes grow at each step

Agents usually work in three steps. They research the existing code, they make a plan, and then they write the code. A mistake made early in this process gets bigger at every step.

![Diagram showing one wrong belief in research leading to about ten wrong plan steps and hundreds of wrong lines of code](images/04-errors-grow.png)

For example, one wrong line of code is only one problem. A wrong step in the plan can lead to many wrong lines of code. If the agent misunderstands something during research, such as which folder a feature is in, that mistake spreads into the plan and then into all of the code that comes after it. This is why it is worth spending time on the spec at the start, when mistakes are still small and cheap to fix.

### Some vague phrases sound clear

A vague phrase can be hard to notice because it sounds like a real instruction. Phrases like "make it fast" or "handle errors properly" seem fine at first, but each one hides a decision that the agent will make by itself.

![Table of phrases that sound clear, the hidden question behind each one, and a clearer version](images/05-sounds-clear.png)

A simple way to test a sentence is to ask whether two different people could read it and build two different things. If they could, the sentence needs more detail.

---

## 3. What a good spec includes

A useful spec has seven parts. Small jobs might only need three of them, while larger features usually need all seven.

![Diagram of the seven parts of a good spec](images/06-seven-parts.png)

**1. Goal.** The goal is one short paragraph that says what we are building and why. For example: "Let students search the library catalog by title or author, so they can check if a book is on the shelf without asking the librarian." If you cannot explain the goal in about three sentences, you probably need to think about it more before you give it to an agent. The goal also helps the agent choose between two options when both of them seem reasonable.

**2. Success checks.** These are the things that must be true when the work is finished, and each one should be easy to check by looking at the result. "Make it look modern" is hard to check because people will disagree about what modern means. "Typing *harry* shows every book with *harry* in the title or author name in under one second" is much better, because anyone can test it. Weak success checks are one of the most common reasons why work follows the spec but still gets rejected.

**3. Rules that must never break.** These rules have to stay true no matter how the agent builds the feature. For the library example, two rules could be "Students can never see another student's borrowing history" and "The mobile app keeps working without any changes." Experienced developers usually know rules like these from problems they have seen before. An agent does not have that experience, so the rules need to be written down.

**4. Boundaries.** This part lists the folders and files that the agent is allowed to change and the ones it should not touch. It should also say what the agent should do if the work seems to need a change outside its area. For example: "Do not change anything in `auth/`. If you think you need to, stop and explain why in your plan." Boundaries are especially important when several agents work on the same project, because they stop one agent from rewriting a large part of the system while another one is adding a small button.

**5. Finish line.** The finish line describes what the work needs before you will accept and merge it. This often includes passing tests, no type errors, updated documentation, and a short screen recording that shows the feature working. The success checks show that the feature works correctly, while the finish line shows that it is ready to be shipped.

**6. Background notes.** These are the things a senior developer would tell a new team member. For example, "We tried a search plugin last year, but it was too slow (see pull request #312)," or "There is a similar search on the staff page in `staff/search.py`, so read it first and reuse its patterns." This section can save the agent from having to rediscover things that the team already knows.

**7. Open questions.** The last part lists what you do not know yet, along with a first step and a safe default for each question. For example: "Should lost books show up in search? First check how the catalog marks lost books, then suggest an answer. Until then, hide them." If you do not write down an open question, the agent will usually decide on an answer without telling you.

### Keeping the spec short

The agent has to read the spec along with a lot of code and other instructions, so a very long spec makes it more likely that some rules will be missed. For a normal feature, one or two pages is usually enough. If there is a lot of background information, it is better to link to it than to paste all of it into the spec.

It also helps to describe the result you want and leave the coding steps to the agent. You may notice that the seven parts above do not include function names or a file-by-file plan. The agent can suggest those in its plan, which I explain in Section 5.

### A short example

Even a single paragraph can include most of the seven parts:

> The search page is slow. Change how it loads data until the page loads in under 2 seconds on the school Wi-Fi test. Do not change the search API that the mobile app uses. Each attempt must make real progress. If you cannot reach 2 seconds in 10 tries, stop and report what you found.

This short request has a goal with a reason, a success check with a number, a rule that must not be broken, a limit on the number of tries, and a clear point where the agent should stop.

---

## 4. Choosing the right size of spec

Not every task needs a long spec. A fifteen-minute bug fix does not need a ten-page document, but a project that will last several months needs a lot more planning. Most work fits into one of three sizes.

![Diagram of three spec sizes: small task, feature, and big project](images/07-spec-sizes.png)

| Size | When to use it | Length | What it includes |
|---|---|---|---|
| Small task | A bug fix or small change done by one agent in about an hour | A few short paragraphs | A goal, three to seven success checks, a short list of files, and a pointer to similar code |
| Feature | Work that takes several days and several pull requests, maybe with more than one agent | One to two pages | All seven parts, often split into smaller tasks |
| Big project | A migration or a new system that takes weeks or months | A full design document | The problem, the end goal, a rough design, the limits, and a rollout plan, with many feature specs under it |

For small tasks, a good tip is that if the spec is longer than the code change, it is probably too long. At the same time, even a small task still needs a goal, a few success checks, and some boundaries, or the results can be surprising.

For features, it is useful to ask the agent to review the spec before it starts. You can ask questions like "What is unclear in this spec?" or "What edge cases are missing?" Agents are often good at finding gaps in a set of instructions.

For big projects, the spec should have a named owner who keeps it up to date. An agent cannot tell whether a spec is old or current, so it will follow whatever version it is given.

---

## 5. Making a plan before writing code

In my opinion, the most useful habit when working with agents is to ask for a plan first and to allow coding only after the plan has been approved. The process usually looks like this:

![Diagram of the plan-first process, with loops back to fix the plan or the spec](images/08-plan-first-loop.png)

1. You write the spec.
2. The agent writes a plan in a file such as `PLAN.md` and then stops. A good plan repeats the success checks, lists the steps in order with the files involved, explains its assumptions, and lists any open questions.
3. You read the plan carefully and correct anything that the agent misunderstood. If the plan shows a gap in your spec, you update the spec.
4. You approve the plan. After this point, the finish line should stay the same for this round of work. If you need to change it, it is better to start a new round of planning than to quietly edit it.
5. The agent builds the feature.
6. You check the result against the spec instead of relying on your memory.

It is important to read the plan slowly, because a plan can sound good and still lead to bad code. Very large plans are also hard for agents to follow, so it usually works better to split big jobs into smaller phases that can be checked one at a time.

### Two kinds of mistakes

Reading the plan also helps you find out where a problem came from.

![Flowchart for deciding whether the agent misread the spec or the spec asked for the wrong thing](images/09-two-mistakes.png)

If the plan misunderstands a spec that was clear, the agent made the mistake, and you should fix the plan. If the plan follows the spec correctly but the result is still not what you wanted, then the spec asked for the wrong thing. In that case, better code would not help, and you need to change the spec.

### When to skip planning

Planning takes time, so it is not always worth it. For quick fixes that are easy to undo and do not affect other parts of the code, it is usually fine to let the agent write the code straight away.

---

## 6. Common spec mistakes

Some specs look complete but still leave the agent guessing. These can be risky because they give the developer a false sense of safety. Below are seven common mistakes and how to fix them.

![Seven common spec mistakes, each with an example and a fix](images/10-spec-traps.png)

1. **Too vague.** A request like "Build a dashboard with the important numbers" does not tell the agent which numbers matter or where they should go. Technical words can be vague too. "Add a retry system" sounds precise, but it does not say how many times to retry, how long to wait, or which actions should be retried. The fix is to replace each fuzzy word with a specific one.
2. **Too much information.** Sometimes the author includes everything they know, with long sections of background. This makes it hard to see what actually matters. A short goal, clear success checks, and links to background documents work much better.
3. **Hidden assumptions.** Phrases like "follow our usual style" only work if the agent knows what "usual" means, and it usually does not. The style rules should be written in a file that the spec points to.
4. **Easy to cheat.** A check like "all tests pass" can be true even when the real problem has not been solved, and "fast enough" without a number will accept almost anything. If a check can be passed without doing the real work, an agent may pass it that way. Real numbers and examples help prevent this.
5. **Too bossy.** Some authors tell the agent every function name, file, and loop to use. This takes away choices that the agent might have made better, and if one of those details is wrong, the result gets worse. It is usually better to describe the result and let the agent plan the code.
6. **Just a complaint.** "The search page is bad, make it better" tells the agent that you are unhappy, but it does not say what to change. A better spec explains what is wrong, who it affects, and what a fixed version would look like.
7. **Out of date.** A spec might have been correct last month but no longer match the project. In that case, you should update the spec and make a new plan before asking an agent to work from it.

All of these mistakes have something in common. A person reading a confusing spec would probably ask questions, but an agent usually will not unless it is told to. Because of this, a spec should be written so that someone can understand it without asking any follow-up questions.

---

## 7. Where to keep specs

Specs should be stored in the code repository, where agents can find them and Git can keep track of every change.

![Example repository layout with AGENTS.md, docs/specs, and docs/projects](images/11-where-specs-live.png)

A common layout uses a short rules file, such as `AGENTS.md`, for the permanent rules that every agent reads at the start of every task. This file should stay small, because every agent has to read all of it every time. Feature specs can go in a `docs/specs/` folder with one file for each feature, and bigger design documents can go in `docs/projects/`. For small tasks, the spec can simply be written in the pull request description.

It is a good idea to keep feature specs out of the rules file, even if it seems helpful for every agent to know about them, because this makes the rules file long and messy.

A few other habits also help. Each pull request should link to the spec it is based on. When an agent finishes, you can ask it to go through each success check and say whether it passed and where in the code it was handled, which makes it more likely that you will find gaps before users do. The Git history of a spec is also useful on its own, because it shows how the team's thinking changed over time.

---

## 8. What a spec cannot do

A spec can explain what you want, but it cannot decide whether your idea is a good one. For example, suppose you ask an agent to add a points-and-badges system to the library website, where students earn a badge for every ten books they borrow. The agent might do excellent work, with clean code and passing tests. However, after thinking about it more, you might realize that the feature could encourage students to borrow books they never read, and that it makes the site more crowded and harder to use. A better spec would not have caught this problem, because the real question was whether the feature should exist in the first place.

![Diagram showing people deciding at the start, agents building in the middle, and people judging the result at the end](images/12-human-at-both-ends.png)

Some people imagine a fully automatic "software factory" where no person writes or reviews any code, and a few experts working on their own projects have come close to this. For most teams, though, it seems safer to keep people involved at two points. At the start, a person writes the spec and decides what to build and what must not break. At the end, a person reviews the result and decides whether it is actually good.

I think this becomes more important over time. AI agents are mostly trained to pass tests, and nothing in that training rewards them for keeping a codebase clean and easy to change. The spec is one of the few places where a team can protect the things that tests do not check, such as the overall design, the boundaries between parts of the system, and lessons from past mistakes. Months later, when the code has grown and nobody remembers why it was built a certain way, the old specs can help explain the reasons.

---

## 9. Example: a spec for a library search bar

Below is a full feature spec for the library search bar that uses all seven parts. It is about 300 words long, and it is also saved as a separate file in [examples/library-search-spec.md](examples/library-search-spec.md). There is no section about how to write the code, because that is the agent's job when it writes its plan.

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

## 10. Trying it yourself

The easiest way to learn this is to try it on a real task.

1. Choose a task from your backlog that is not trivial.
2. Write a spec with the seven parts and try to keep it to one or two pages. You can start from the template in [templates/spec-template.md](templates/spec-template.md).
3. Run the checker in this repo. It looks for missing sections, vague words, and specs that are too long.

   ```bash
   python tools/spec_check.py examples/library-search-spec.md
   ```

4. Give the spec to an agent in plan mode, correct its plan where it misunderstood you, and update your spec if you find parts that are unclear.
5. When the work is finished, go through the success checks one by one and ask the agent to show where each one is handled in the code.

Any gaps you find will show you how your spec could be improved. It is much easier to fix a spec than to fix a pull request that went in the wrong direction.

---

## Conclusion

AI agents have made writing code much faster, but they have not removed the need for clear thinking. When agents do most of the typing, the spec becomes one of the most important things a developer writes. A vague spec leads to different results from different agents, and mistakes made in the early steps grow as the work moves from research to planning to code.

A good spec includes a goal, success checks, rules that must never break, boundaries, a finish line, background notes, and open questions, and it should be kept as short as possible. Asking the agent for a plan before it writes any code makes it easier to catch misunderstandings early. Specs should also match the size of the job, be stored in the repository, and be kept up to date.

Finally, a spec can only describe what you want. It is still up to people to decide whether a feature is worth building and whether the final result is good enough.

---

## Files in this repo

| Path | Description |
|---|---|
| `README.md` | This brief |
| `images/` | The diagrams used in the brief (PNG), with editable SVG versions in `images/src/` |
| `templates/spec-template.md` | A blank spec with the seven parts |
| `examples/library-search-spec.md` | The example spec from Section 9 |
| `tools/spec_check.py` | A small Python script that checks a spec for missing parts and vague words |

---

**Previous:** [Part 4: What the Agent Sees](../04-what-the-agent-sees/README.md) · [Back to all parts](../README.md)
