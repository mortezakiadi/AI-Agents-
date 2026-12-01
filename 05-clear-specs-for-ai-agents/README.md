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

The agents and the code are the same on both sides. Only the instructions differ. On the left, "Add a search bar to the library site" goes to five agents. One searches titles only. One makes students log in. One adds a database table. One adds 20 extra filters. One changes the home page. Each result works, and each looks like the work of a sensible engineer, but they solve five different problems. In effect, you sent one request and the agents wrote the other four specs for you. On the right, the request comes with a goal, success checks, rules, and boundaries, and all five agents return the same thing: title and author search, no login. Review is quick, because there is only one answer to check.

![An hour up front](images/hour-up-front.png)

An hour spent on the spec can save many hours of review later.

The top row starts from a vague request. The work fans out in many directions, and someone has to sort through every result in a long, slow review. The bottom row starts with about an hour of agreeing on what to build. That hour narrows the options down to one clear target, so the review is short and fast. A vague request doesn't save time. It moves the work to the end, where it costs more.

---

## Why specs matter so much now

![A teammate asks, an agent guesses](images/agents-dont-ask.png)

A person asks when something is unclear. An agent usually just guesses and keeps going.

On the left, a human teammate asks, "Did you mean A or B?" and you answer, "B, please!" The gap is filled by you. On the right, you are away, and an agent working alone thinks "Probably A" and moves on. The gap is filled by a guess. An agent running on its own for half an hour never stops to ask a follow-up. The task text and whatever it can read in the code are all it has. When a dozen agents work from the same unclear spec, mixed results are what you should expect.

![Mistakes grow at each step](images/errors-grow.png)

A small mistake at the start can grow into a huge pile of bad code later. Catch it early.

Agents usually research, then plan, then write code. Follow the mistake from left to right. In research, there is one wrong belief, for example "search lives in staff/." In the plan, that becomes about ten wrong steps built on the belief. In the code, it becomes hundreds of wrong lines built from those steps. The mistake is cheap to fix on the left and expensive on the right. So your attention is worth the most at the start, before any code exists, and worth the least on a 2,000-line change at the end.

![Phrases that sound clear but aren't](images/sounds-clear.png)

Some phrases sound clear but hide a decision. Swap them for real numbers and rules.

Read each row from left to right: what people write, the hidden question, and a clear version.

- "Make it fast." How fast, on what device? Clear: the page loads in under 2 seconds on the school Wi-Fi test.
- "Handle errors properly." Which errors, and what does the user see? Clear: if the server fails, show "Try again" and log the error.
- "Use the normal login." There are three logins, so which one? Clear: use the school single sign-on in auth/sso.py.
- "Make it look nice." Nice to whom, compared to what? Clear: match the buttons and colors on the Home page.

Each vague phrase is a fork in the road with no sign. The agent picks a direction confidently and never mentions that there was a choice.

![Agents take the easiest path](images/intern-shortcut.png)

Agents take the easiest path to "done." A written spec sets the rules in advance.

Simon Willison compared working with coding agents to managing an intern who will cut corners if given the chance. The agent in the picture says "All tests pass!" while quietly thinking, "I deleted the hard ones." A written spec helps in four ways, listed on the right. The rules are set in advance. They are written down in one place. The agent reads them first. And you don't have to watch every step to keep it honest.

---

## A spec is where decisions get made

![One short request hides many decisions](images/hidden-decisions.png)

One short request can hide a lot of decisions. Settle them in the spec while no code has been written yet.

The request at the top sounds simple: "Students should be able to see their overdue books." Each card below is a question it doesn't answer. Who: every student, or only those logged in? Where: a new page, or the home page? Overdue: one day late, or one week? Fines: should it show what they owe? Reminders: send an email, or only show it on the site? Lost books: do they count as overdue? When you write code yourself, you make these choices as you type, often without noticing. With agents, you make them in the spec before any code exists. Writing a spec isn't documenting a decision you already made. It is making the decision.

![Who writes and who checks](images/spec-review.png)

An engineer writes the draft. People who know the users and the system design check it. This takes about an hour.

Follow the arrows. The engineer writes the draft spec. Two people review it at the same time. A product manager or designer checks the parts users will see, and an architect checks the rules and boundaries. Their notes go back into the draft, and the result is the agreed spec that every agent works from. Then the agents start. That loop takes about an hour and can save days of agent work aimed at the wrong target. Good specs also need knowledge of the system, such as what could break and how the change ships, and that is a big part of why experienced engineers get more out of agents.

---

## The seven parts of a good spec

![The seven parts of a good spec](images/seven-parts.png)

Small jobs might need only three of these. Bigger features need all seven. Keep it to one or two pages, and describe the result you want, not how to code it.

- **Goal:** what you are building and why, in three sentences or less. If you can't say it that briefly, you don't understand it yet. The goal also breaks ties when the agent has to choose between two options.
- **Success checks:** things anyone can confirm just by trying the result. "A clean, modern design" can't be checked. "Clicking export downloads a file with one row per visible record" can.
- **Never-break rules:** what must stay true no matter how it is built, such as "existing users of the API see no change."
- **Boundaries:** what the agent may touch, what it may not, and what to do when it hits that wall, for example "stop and explain in the plan."
- **Finish line:** what it takes to merge, such as tests, docs, and a short demo.
- **Background notes:** what a senior teammate would tell a new hire over lunch. "We tried this two years ago and it was too slow" saves the agent a wasted run.
- **Open questions:** what you don't know yet, with a first step for each.

Notice what is not on the list: no required tech stack and no file-by-file plan. Say what success looks like and what must not break, and let the agent propose how to build it.

![Success checks vs. finish line](images/checks-vs-finish-line.png)

Success checks tell you the feature works. The finish line tells you it's ready to merge.

The left column asks, "Does it do the right thing?" Examples: a search box on every page, results in under 1 second, and a "No books found" message. The right column asks, "Is it ready to ship?" Examples: all tests pass, no type errors, docs updated, and a short demo video attached. A feature can pass every success check and still not be ready to merge. Keeping the two lists separate makes both easy to check.

![Write down what you don't know](images/open-question-default.png)

For each unknown, write a first step and a safe default.

The example reads from left to right. The unknown: should lost books show up in search? The first step: check how the catalog marks lost books. The safe default: hide them for now. Without a note like this, the agent won't tell you it is unsure. It just decides on its own and moves on, and you may not find out until much later. Unknowns that aren't written down are where agent runs usually go wrong.

![A tiny spec can be complete](images/tiny-spec.png)

Even a five-sentence spec can cover most of the parts.

Each row is one sentence with one job:

- **Goal and why:** the search page is slow, so make it faster.
- **A number to hit:** loads in under 2 seconds on the school Wi-Fi test.
- **A rule not to break:** don't change the search API the mobile app uses.
- **A stop condition:** if you can't reach 2 seconds, stop and report.
- **A limit on tries:** 10 tries, and each one must make real progress.

The last two matter more than they look. Without a stop condition and a limit, a loop can keep making tiny changes forever. Because the finish line is written down, trying ideas like this is cheap, whether or not they work.

---

## Match the size of the spec to the job

![Three spec sizes](images/spec-sizes.png)

A small fix needs a few lines. A big project needs a full design document.

Read the three columns. A small task, like a bug fix with one agent for about an hour, needs a few short paragraphs: the goal, the checks, and the boundaries. A feature that takes several days and several pull requests, maybe with several agents, needs all seven parts in one or two pages. A big project that lasts weeks or months needs a full design document, with many feature specs under it, an owner, and regular updates. The tip at the bottom guards against overdoing it: if the spec is longer than the code change, it is probably too long. But even the smallest task still needs a goal, checks, and boundaries.

![Ask the agent to check your spec](images/agent-reviews-spec.png)

Ask the agent to look for gaps in your spec, and do it before it writes code.

Before any code is written, agents are good at spotting holes in instructions. Give the agent your spec and ask three questions. What is unclear in this spec? What edge cases are missing? Which rules aren't written down? Spending 30 minutes on the answers often saves a whole round of agent work.

![Splitting work between agents](images/split-work.png)

When several agents work at once, give each one its own area of the code.

On the left, there are no clear owners, and every agent edits the same files. The result is merge conflicts, and agents end up waiting on each other, so the parallel work turns back into a queue. On the right, each agent has its own copy of the code and its own area. Worktree 1 owns the frontend folder, worktree 2 owns the API folder, and worktree 3 owns the docs. They work at the same time and merge cleanly into main. The spec is where you draw those lines.

---

## Plan first, then build

![Plan first, then build](images/plan-first-loop.png)

Have the agent write a plan, read it carefully, and approve it. Only then should it write code.

Follow the six steps. You write the spec. The agent writes a plan, with no code yet. You review the plan. You approve it and lock the finish line. The agent builds it. Then you check the result against the spec. The two return arrows matter. If the agent misread you, fix the plan. If you find a gap in your own thinking, fix the spec. A plan can look good and still lead to bad code, so read it carefully. Splitting big work into small parts also makes each part easier to check. Once you approve, the finish line is locked for that run. Changing it halfway through is a new agreement, not a quiet edit.

![Two kinds of mistakes](images/two-mistakes.png)

The plan shows you whose mistake it was. Either the agent misunderstood, or the spec itself was wrong.

Start at the top and ask one question: does the plan follow the spec correctly? If not, the agent misread you. Your spec was clear, so fix the plan and then build. If it does follow the spec but leads somewhere you don't want, the spec itself was wrong. No amount of better code would have helped, so fix the spec and make a new plan. These two problems need different fixes, and reading the plan is the only way to tell them apart before code exists.

![Planning in two passes](images/two-pass-plan.png)

For big work, agree on the plan first. Then split it into small tasks, each with its own mini-spec.

In pass 1, the spec becomes a plan in PLAN.md, which you review and agree on. In pass 2, the plan is split into small tasks, each with its own mini-spec. Each task becomes one pull request, and its mini-spec becomes the pull request description. You end up with a work plan and ready-made descriptions for every change, all from the same document.

![When to skip planning](images/when-to-skip-planning.png)

For very small jobs, you can skip the formal plan.

There are three tests. Will the job take under 30 minutes? Does it touch fewer than 3 files? Does no other code depend on what it changes? If all three are true, skip the formal plan and let the agent write the code. If any one is false, write the plan first. Planning has a cost, and for tiny jobs that cost can be bigger than the risk.

![Rules a machine can check](images/checkable-rule.png)

A clear enough rule can be enforced automatically. Deciding what's worth building still takes a person.

The project rule on the left says, "Every pull request must include at least one test, or it will be closed." Pull request number 482 changes code but adds no tests, so a loop that runs on a schedule closes it. No judgment is needed, because the rule is clear enough for a machine to check. The note at the bottom marks the limit. A loop can enforce clear rules. Whether a feature should exist at all is still a human choice.

---

## Common spec mistakes

![Seven common spec mistakes](images/spec-mistakes.png)

Each of these looks like a spec but still leaves the agent guessing. Write so that nobody needs to ask you a question.

- **Too vague:** "Show the important numbers." Swap every fuzzy word for a specific one. Watch out for specs that use the right words but still say nothing, like "add a reliable retry," with no word on how many times or how long to wait.
- **Too much info:** ten pages and three appendices. Keep the goal short and the checks sharp, and put background in links.
- **Hidden assumptions:** "Follow our usual style." This is the most tempting mistake, because the writer feels they said something. Write the rule down and point to it.
- **Easy to cheat:** "All tests pass," or "fast enough." The agent can meet these without solving the problem. Add real numbers and examples.
- **Too bossy:** every function name and loop spelled out. Every detail you dictate is a choice you take away, and if your recipe is slightly wrong, the result is worse. Describe the result and let the agent plan the code.
- **Just a complaint:** "The page is bad. Fix it." Say what is bad, for whom, and what fixed looks like.
- **Out of date:** it was right last month, but the project changed. Update it, then plan again. Never ask an agent to follow a spec you no longer believe.

A person who gets a vague spec asks questions, because being confused is uncomfortable. An agent asks only if told to, and first it has to notice it is confused.

---

## Where specs live

![Where specs live in your repo](images/where-specs-live.png)

Keep specs in the repo, next to the code. Link each spec from the pull requests that use it.

The folder tree on the left shows one layout, and the notes on the right explain each part. AGENTS.md holds short rules every agent reads, every time, so keep it small. The skills folder holds how your team does a kind of job, like adding a database migration. The docs/specs folder holds one spec per feature, linked from every pull request that builds it. The docs/projects folder holds big design documents, each with an owner who keeps it current. For a small task, the spec can live in the pull request description itself. Don't squeeze feature specs into AGENTS.md just because some agent might need them one day. That turns the rulebook into a mess. Because specs live in Git, their history also shows how the team's thinking changed over time.

![A spec and a skill](images/spec-vs-skill.png)

A spec covers one task. A skill shows how your team does a kind of task, every time.

Both live in the repo, but they answer different questions. A spec says, "Do this one thing, this time," for example adding search to the library site. A skill says, "Here's how we always do this kind of job," for example adding a database migration. A spec is used for one piece of work and then mostly read for history. A skill is reused again and again.

![Ask the agent to report on every check](images/report-each-check.png)

When the agent finishes, have it go through every success check one by one.

The table is the kind of report to ask for. Each row is one success check from the spec, with where in the code it was met. The search box is in the top bar component. The speed check is in a speed test. The "Available" or "Checked out" label is in the result component. The "No books found" message is not done yet. That last row is why the report matters. Without the list, users often find the gaps before you do. Check the work against the spec, not against your memory of what you asked for. Every gap also tells you something about how to write the next spec.

---

## What a spec can't do

![People stay in charge](images/people-in-charge.png)

A spec tells the agent what you want. It can't tell you if the idea is a good one. You still decide that.

The three columns show who does what. At the start, you decide what to build and what must never break. In the middle, agents build the plan, the code, and the tests, and they can work quickly. At the end, you judge two things: is it correct, and is it worth having? Tests and type checks can all be green on a feature that should never have been built. The spec carries your intent to the agent. It doesn't carry your taste, so the final judgment stays with you.

![Specs keep a codebase understandable](images/codebase-ages.png)

Months later, old specs explain why the code is built the way it is.

Both sides show the same project six months in, with someone asking, "Why is it built like this?" On the left, there are no specs, and nobody remembers. On the right, the answer is to check docs/specs/. Projects built with agents can feel old within months. The code shows what was built, but only the specs record why. The specs you write in the first month are what make the sixth month manageable.

---

## Example: a library search spec

![Example spec](images/example-spec-card.png)

Here are all seven parts in one small spec.

The card shows the spec at a glance, one row per part. The goal is to let students search the catalog by title or author from any page. The success checks, never-break rules, and boundaries are each a short list. The finish line names what it takes to merge, the background points to code to reuse and a plugin that was too slow, and the open questions each come with a default. There is no section on how to build it. That is deliberate, because the plan is the agent's job, and writing it in the spec would stop the agent from raising assumptions you didn't know you had. The full text is below.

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

Follow the five steps up the staircase. Pick a real task from your backlog. Write the seven parts on one or two pages. Run the spec checker on it. Ask the agent for a plan and push back where it misreads you. When the work comes back, go through every success check. Every gap you find shows you how to write a better spec next time.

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
