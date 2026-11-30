# Inside an AI Agent

The model, the harness, and the loop, explained with pictures.

![Cover](images/cover.png)

*Part 3 of 5 · [All parts](../README.md)*

---

## The big idea

An agent is an AI model plus everything built around it. That "everything" is called the harness. Most of what makes an agent good or bad comes from the harness.

---

## Model + harness

![Talking is the easy part](images/talk-vs-act.png)

Old assistants could talk. An agent also has to act safely, remember its work, and know when it is done.

![The model and the harness](images/model-plus-harness.png)

You rent the model from an AI company. You build the harness around it.

![Same model, different harness](images/same-model-different-harness.png)

On one test, the same model jumped from near the bottom to near the top. The only thing that changed was the harness.

![The seven parts of a harness](images/harness-parts.png)

A harness has seven main parts. Each one is a bit boring, and each one matters.

![Small tool details matter](images/tool-details-matter.png)

Small details in the tools make a big difference. One team cut errors a lot just by asking for full file paths.

![Start simple](images/start-simple.png)

Sometimes you don't need an agent at all. Try the simplest option first.

---

## When things go wrong

![Don't just blame the model](images/blame-the-harness.png)

When an agent does something silly, people often blame the model. A better question is what you could add to the harness to stop it.

![The harness gap](images/harness-gap.png)

A model always does better on a clean test than on your real work. Closing that gap is your job.

---

## The parts, one by one

![Files and Git](images/filesystem-and-git.png)

The agent forgets, but files remember. Git also lets a person review small, clear changes.

![The basic agent loop](images/tool-loop.png)

The agent thinks, uses a tool, looks at the result, and repeats. Most agents get a shell, which is powerful and also risky.

![The sandbox](images/sandbox.png)

A sandbox is a closed-off space for the agent. If something goes wrong, the damage stays inside.

![How a hidden instruction became an attack](images/prompt-injection.png)

This really happened in 2026. A bot that reads strangers' text should never hold publishing passwords.

![Give the agent eyes](images/agent-with-eyes.png)

A built-in browser lets the agent see its own work. That's how one agent noticed a page was broken on phones.

![How file-based memory works](images/memory-file-cycle.png)

The model doesn't learn while you use it. It "remembers" by reading and updating a file like AGENTS.md.

![A dangerous combination](images/dangerous-trio.png)

Private data, untrusted text, and a way to send data out should never all be in one place.

![Too many tools](images/too-many-tools.png)

Every tool's description is sent on every turn. Ten focused tools beat fifty that overlap.

![Hook or tool?](images/hook-or-tool.png)

If something must always happen, use a hook. If the agent should choose when to do it, use a tool.

![Skills are loaded only when needed](images/skills-on-demand.png)

Each skill is a folder of how-to steps for one kind of job. The agent opens it only when it needs it.

![A popular collection of skills](images/skills-collection.png)

Skills became the main way to reuse good workflows in 2026.

![Hooks turn requests into rules](images/hooks.png)

Asking an agent to do something is a request. A hook makes it a rule that always runs.

![What to record](images/what-to-log.png)

Keep logs from the start. You'll want them the first time something breaks.

---

## Turn each mistake into a fix

![Turn each mistake into a lasting fix](images/mistake-becomes-rule.png)

When the agent makes a mistake, add a rule, a hook, or a check so it can't happen again. Your harness ends up shaped by your own mistakes, which is why you can't just download a good one.

---

## The Ralph loop

![The Ralph loop](images/ralph-loop.png)

This is a simple loop. Each round starts fresh and reads its progress from files, and it keeps going until the task list is empty.

---

## Planning lessons

![Small phases you can check](images/small-phases.png)

A plan that reads well can still build badly. Plan in small steps that you can actually check.

![Two ways to run a software factory](images/two-factories.png)

About an hour of planning up front lets agents work faster without losing quality.

---

## What a harness can't fix

![What checks can and cannot see](images/what-checks-cannot-see.png)

Hooks can check that tests exist. They can't tell whether the code is any good. A person has to judge that.

![Stack reviewers](images/stack-reviewers.png)

Different reviewers catch different bugs, so use more than one. The last check should still be a person reading the code.

---

## Real tools

![Different tools, same parts](images/same-parts-different-shapes.png)

Different coding tools look different, but they use the same parts underneath.

![Harness kits](images/harness-kits.png)

Kits now give you the basics ready-made. Start with a rough version and improve it.

![Brain, hands, and session](images/brain-hands-session.png)

Newer agents split into a brain, hands, and a session log. If the brain crashes, a new one picks up from the log.

---

## The harness keeps changing

![As models improve, the harness changes](images/harness-changes-shape.png)

When models get better, some parts aren't needed anymore. New work then brings new parts.

![Models and harnesses shape each other](images/trained-with-harnesses.png)

Models are trained inside certain harnesses. That's why the same model can feel different in different tools.

![A simple weekly habit](images/weekly-habit.png)

Once a week, pick your biggest problem and add the missing part. Over time, the harness ends up fitting the way you work.

---

## Summary

- Model + harness = agent. The harness makes most of the difference.
- When something goes wrong, ask what the harness was missing.
- Files and Git, a sandbox, few tools, hooks, and logs are the key parts.
- Turn every mistake into a rule, a hook, or a check.
- A harness can't tell whether code is any good. A person does that.

---

**Previous:** [Part 2: Finding Where You Stand](../02-finding-where-you-stand/README.md) · **Next:** [Part 4: What the Agent Sees](../04-what-the-agent-sees/README.md) · [All parts](../README.md)
