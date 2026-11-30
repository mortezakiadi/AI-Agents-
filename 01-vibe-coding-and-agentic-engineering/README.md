# Vibe Coding and Agentic Engineering

How careful should you be when an AI writes your code?

![Cover](images/cover.png)

*Part 1 of 5 · [All parts](../README.md)*

---

## The big idea

AI agents can now write code that works. That part is easy. The hard part is what comes after: checking the code and being responsible for it. How careful you need to be depends on what could go wrong.

---

## What is vibe coding?

![Vibe coding in three steps](images/vibe-coding-steps.png)

Andrej Karpathy came up with the name "vibe coding" in early 2025. You ask the AI for code, you accept it without reading it, and you paste any errors back in. He said it was for weekend projects you throw away.

## What is a diff?

![What a diff looks like](images/what-is-a-diff.png)

A diff is the list of changes the AI made. Red lines were removed and green lines were added. Vibe coders don't read it.

## Why it can go wrong

![Day 1 it works, day 8 it breaks](images/a-week-later.png)

It might work on day one. A week later something breaks, and nobody understands the code. The person never read it, and the AI doesn't remember writing it.

---

## It depends on the stakes

![Low stakes and high stakes projects](images/same-tool-different-stakes.png)

On a side project with no users, a mistake is cheap, so vibe coding is fine. On an app that handles money, every change needs to be read.

![Habits can follow you](images/habit-slip.png)

The danger is carrying the same habit from one to the other. The fix is to put safety rules into the project settings, so you don't have to rely on memory.

---

## One name, two very different things

![Careless and careful ways of working](images/two-workflows.png)

People started calling careful AI work "vibe coding" too. That caused a lot of confusion.

![Better names for the careful way](images/better-names.png)

So people suggested new names. The test is simple: do you still care about the code?

![Skills that matter more now](images/skills-shift.png)

Typing code fast is worth less now. Judgment and checking work are worth a lot more.

---

## The five zones

![Five zones of working with AI](images/five-zones.png)

Most of us move between these zones every day. That's normal. Just pick the right zone for the task.

![Zone 3 can look like zone 4](images/zone3-looks-like-zone4.png)

The most dangerous spot is being in zone 3 while thinking you're in zone 4. The code looks fine, but there's no real plan and not enough tests behind it.

---

## The inner loop and the outer loop

![Inner loop and outer loop](images/inner-outer-loop.png)

The inner loop is writing and running code. Agents made it fast. The outer loop is everything around it: deciding, reviewing, shipping, and fixing. Most of the work is there now.

![A triage loop](images/triage-loop.png)

Agents can help with the outer loop too. For example, a loop can sort a busy project's pull requests every day. It never merges anything, though. A person does that.

---

## How far can automation go?

![Six levels of automation](images/automation-levels.png)

People describe AI coding in levels, like self-driving cars. At level 5, the "lights-off factory," no human writes or reads the code.

![Where developers really are](images/where-people-are.png)

Most people are around level 2, even if they think they're higher.

![Teams that tried the top level](images/top-of-ladder.png)

A few teams have tried level 5. They were top engineers working on their own projects.

![More code, lower quality](images/more-code-lower-quality.png)

Across many teams, more AI has meant more code but lower quality. AI is trained to pass tests. Nothing in its training rewards code that is easy to change later.

![Two ways to run a software factory](images/two-factories.png)

A better way is to spend about an hour planning first. Then agents can build two to three times faster and still keep good quality.

---

## A better name: agentic engineering

![Agentic engineering](images/agentic-engineering-name.png)

In 2026, Karpathy suggested "agentic engineering." You direct agents, and doing it well takes real skill.

---

## Four habits

![Plan, direct, test, own](images/four-habits.png)

Plan, direct, test, and own. If one is missing, the others start to fail. If you are starting from zero, set up tests first.

![Writer agent and checker agent](images/maker-and-checker.png)

One agent writes and a different one checks. The writer should never grade its own work.

---

## Three kinds of tools

![Three generations of tools](images/tool-generations.png)

There's autocomplete, chat agents, and agents that run on their own. New kinds don't replace old ones. Each one is good for different jobs.

![The model and the harness](images/model-plus-harness.png)

Most of the difference between tools comes from the "harness," which is everything built around the AI model. [Part 3](../03-inside-an-ai-agent/README.md) explains this.

---

## Who wins and who is at risk

![Experienced developers and beginners](images/seniors-and-beginners.png)

Agents make experienced developers much stronger. Beginners might skip the practice they need, so keep asking yourself if you're learning.

![What developers expected and what was measured](images/productivity-study.png)

In a 2025 study by METR, 16 experienced developers expected AI to make them 24% faster. They were actually 19% slower. Afterwards, they still believed they had been 20% faster.

![The speed-up depends on the task](images/gains-by-task.png)

The speed-up is real, but it depends on the task. New projects with good specs gain the most.

---

## A normal day with agents

![A day of work with agents](images/working-day.png)

In the morning you write short specs and send tasks to agents. Then you spend most of the day reviewing. You type less, but you make many more decisions.

![Get a second opinion](images/second-opinion.png)

A good trick is to have one company's model write the code and another company's model review it. Where they disagree, there is often a bug.

![Five things that surprise people](images/surprises.png)

A few things surprise people. You still have plenty of work, but it's a different kind of work. Clean projects get better results. Code built by agents can get messy within months.

---

## The main rule

![Freedom should match what you can check](images/autonomy-tiers.png)

Give an agent as much freedom as you can check. A client's live app gets very little. An old project with no users can get a lot.

![A person must answer for the code](images/someone-must-answer.png)

Agents can do more every year. A person still has to answer for the code.

---

## Try this

![Check your last five sessions](images/check-your-sessions.png)

Look back at the last five times agent code went into a real project. Answer these four questions for each one. Then ask if the stakes were low enough for the sessions where you were vibe coding.

---

## Summary

- Vibe coding is fine for throwaway work and risky for anything real.
- Agents made coding fast. Reviewing and checking are now most of the job.
- Plan, direct, test, own.
- Give agents only as much freedom as you can check.

---

**Next:** [Part 2: Finding Where You Stand](../02-finding-where-you-stand/README.md) · [All parts](../README.md)
