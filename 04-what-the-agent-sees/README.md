# What the Agent Sees

Context engineering, explained with pictures.

![Cover](images/cover.png)

*Part 4 of 5 · [All parts](../README.md)*

---

## The big idea

When you work with an AI agent, the message you type is a tiny part of what it reads. Most of the rest is chosen by the tools around it. Choosing what goes in is called context engineering.

---

## What's in the window?

![What fills the context window](images/context-window.png)

The context window is the agent's working memory. What you type is usually a tiny slice of it. Tool results tend to fill the most room.

![A prompt and a context](images/prompt-vs-context.png)

A prompt is one message. Context is everything the AI rereads at each step, and it keeps changing.

![The model starts fresh every time](images/starts-fresh.png)

The model forgets everything between calls. That's why the window is the only thing you can control.

![Everything you add costs you every turn](images/paid-every-turn.png)

Whatever you add gets sent again at each step. That costs time and some of the AI's focus.

![Let the files remember the rules](images/files-remember-the-rules.png)

Context can also protect you. If a client project keeps its strict rules in a file, you don't have to remember them yourself.

---

## Keep the desk tidy

![A messy desk and a tidy desk](images/tidy-desk.png)

Think of the window as a desk. A good setup keeps only the current task on it and files everything else away.

---

## Writing a good AGENTS.md

AGENTS.md is a rules file the agent reads at the start of every task.

![What two studies found](images/agents-md-studies.png)

Two studies looked at these files. Files written by people helped. Files written by an AI mostly added cost.

![What belongs in AGENTS.md](images/earned-lines.png)

Only write what the agent can't see in the code. Every line should come from a real mistake.

![A checklist, not a handbook](images/checklist-not-guidebook.png)

Keep it short, like a pilot's checklist. Many people keep theirs under 60 lines.

![A rules file decays](images/file-growth.png)

If nobody looks after it, the file grows and goes out of date. Add a line after a mistake, and take it out once the problem is fixed.

![AGENTS.md became an open standard](images/open-standard.png)

AGENTS.md is now an open standard, used by tens of thousands of projects.

![Warnings can plant the wrong idea](images/pink-elephant.png)

Mentioning something puts it in the agent's head. Use a specific rule instead of a vague warning.

![One root file plus one per folder](images/rules-file-hierarchy.png)

Big projects can have one small root file plus a file in each folder. The agent reads the closest one.

---

## Where you say it matters

![What gets attention](images/attention-order.png)

Some things always sit near the front of the window. Chat and tool results keep piling up and push older things out of view.

![Chat fades, files last](images/chat-fades.png)

If you told the agent something in chat a while ago, it may be lost. Put lasting rules in files, hooks, or the code itself.

![Most setups have too many tools](images/too-many-tools.png)

Most setups have more tools than they need. Each extra tool takes up attention at every step.

---

## Context rot

![Quality drops as the window fills](images/context-rot.png)

As the window fills up, the agent gets worse. Try to stay around 40% full, and wrap up once you pass 60%.

![Five warning signs](images/rot-warning-signs.png)

Watch for these signs. If you see two of them, stop.

![Once a session goes bad, start over](images/ball-in-the-gutter.png)

Pushing a bad session rarely works. Start a fresh one and bring only what still matters.

![Same size, very different value](images/same-size-different-value.png)

How full the window is matters. What's in it matters just as much.

---

## Three fixes

![Compaction](images/compaction.png)

Replace the earliest part of the window with a summary. It works best when you ask for a progress note yourself.

![Offloading](images/offloading.png)

For a huge log, keep the start and the end. Save the rest to a file the agent can open if it needs to.

![Reset](images/reset.png)

Write a handoff note and start a fresh session. A tool that does none of these three things is really just a chat window.

---

## Teaching through files

![Three levels of keeping rules up to date](images/memory-levels.png)

The model doesn't learn while you use it. It learns from the files it reads. Review the rules file regularly, and have a person approve every change.

---

## Searching vs. reading

![Similarity search vs. reading on demand](images/retrieval-vs-reading.png)

For code, it's usually better to let the agent search and read the files itself. Pasting in "similar" chunks often brings in the wrong files. Search tools are still useful for outside docs and old incident notes.

---

## Connected servers (MCP)

MCP is a standard way to plug outside tools into an agent, like a database or a calendar.

![Servers eat the window](images/server-budget.png)

Each server's list of tools is sent at every step. Five big servers can use 25,000 tokens before any real work starts.

![A tool description can hide an attack](images/poisoned-tool.png)

A tool's description can hide instructions. The agent can't tell them apart from yours.

![Break one leg](images/break-one-leg.png)

An attack needs private data, untrusted text, and a way to send data out. Take away any one of them.

![Treat servers like packages from strangers](images/treat-servers-like-packages.png)

Treat every server like code from a stranger. Most setups have at least two servers they could remove.

---

## Common mistakes

![Eight common context mistakes](images/context-mistakes.png)

Here are eight mistakes people make with context, with a fix for each one.

---

## The bigger picture

![When the outer loop gets skipped](images/tired-reviewer.png)

Many teams now make lots of code and skip review. Messy context turns into bad pull requests, and tired reviewers approve them anyway.

![Two ways to run a software factory](images/two-factories.png)

The fix is more planning at the start. Removing review only hides the problems.

![Three problems with planning ahead](images/planning-problems.png)

Planning has its own traps, though.

![Small phases you can check](images/small-phases.png)

So plan in small steps, and check each one before moving on.

![A clean context and a clear spec](images/spec-and-context.png)

A clean context and a clear spec work together. [Part 5](../05-clear-specs-for-ai-agents/README.md) is about the spec.

---

## Summary

- Your prompt is a tiny part of what the agent reads. Choose the rest carefully.
- Write AGENTS.md yourself, and keep it short.
- Put lasting rules in files, not in chat.
- Stay around 40% full. When a session goes bad, start over.
- Treat every connected server like code from a stranger.
- Plan in small steps you can check.

---

**Previous:** [Part 3: Inside an AI Agent](../03-inside-an-ai-agent/README.md) · **Next:** [Part 5: Clear Specs, Better Code](../05-clear-specs-for-ai-agents/README.md) · [All parts](../README.md)
