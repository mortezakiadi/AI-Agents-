# Inside an AI Agent

**A technical brief on the model, the harness, and the loop**

![Cover picture showing the formula agent equals model plus harness](images/cover.png)

*November 2026 · Part 3 of the series. [Back to all parts](../README.md)*

---

## Contents

1. [Introduction](#introduction)
2. [What a harness is](#1-what-a-harness-is)
3. [Most failures are harness problems](#2-most-failures-are-harness-problems)
4. [A walk through the parts](#3-a-walk-through-the-parts)
5. [Every mistake becomes a rule](#4-every-mistake-becomes-a-rule)
6. [The Ralph loop](#5-the-ralph-loop)
7. [What we learned about planning ahead](#6-what-we-learned-about-planning-ahead)
8. [What a harness cannot fix](#7-what-a-harness-cannot-fix)
9. [Harnesses in real products](#8-harnesses-in-real-products)
10. [As models improve, the harness changes shape](#9-as-models-improve-the-harness-changes-shape)
11. [Conclusion](#conclusion)

---

## Introduction

Early computer assistants could talk. You could press a button, say something, and get an answer back, and some could even read web pages out loud. What they could not do was act. They could not change a file, run a program, or remember what you asked them yesterday.

Today's AI models are very good at conversation, but it turns out that conversation is the smallest part of the problem. Two agents built on exactly the same model can behave completely differently. On one coding benchmark called Terminal-Bench, two agents using the same model landed in very different places, one near 30th and the other in the top five. The difference came from everything built around the model: its ability to touch things safely, to remember things, and to know when it is finished.

That wrapper around the model is called the **harness**. A simple way to say it is:

> **Agent = Model + Harness**

You rent the model from an AI company. The harness is everything else, including memory, the actions the agent can take, how it recovers from mistakes, and how its work is organized. In this brief, I go through what a harness contains, why most agent failures are really harness problems, and what a harness can and cannot fix.

A common question is whether better models will make the harness unnecessary. The answer is partly yes, but not in the way people expect. Every model upgrade makes some parts of the harness unnecessary, but it also makes new kinds of work possible, and that new work needs new parts. I come back to this at the end.

---

## 1. What a harness is

A raw model on its own is not an agent. It can only send back text. It cannot open files or run tests, it forgets everything between calls, and it sometimes says a task is done when nothing has actually been changed. A harness turns it into an agent by giving it state, tools it can actually run, feedback loops, and rules that are actually enforced.

![The model in the middle, surrounded by the parts of the harness](images/model-plus-harness.png)

A harness usually has seven parts:

![Seven cards, one for each part of a harness](images/harness-parts.png)

1. **State and memory:** the system prompt and the context that builds up over time, such as AGENTS.md, skill files, and prompts for helper agents.
2. **Tools:** the actions the agent can take, like editing files, running shell commands, searching, fetching web pages, and connecting to other services.
3. **Where it runs:** a sandbox, a container, or its own copy of the code.
4. **Control flow:** the main loop, starting helper agents, and routing work.
5. **Enforcement:** hooks, permission gates, and fixed rules written in code.
6. **Persistence:** files on disk, Git, and a log of the session.
7. **Observability:** logs, traces, and meters for cost and time.

The clearest evidence for how much the harness matters comes from an experiment where the model stayed the same. One team that builds agent tools changed only the harness around a coding model. The agent moved from the bottom third of a well-known coding benchmark into the top five, and its score went from the low 50s to the mid 60s. Their summary was that a decent model with a great harness will usually beat a great model with a bad harness.

![A leaderboard showing the same model moving from the bottom third to the top five](images/same-model-different-harness.png)

One part of the harness that people often underrate is the design of the tools themselves: their names, their descriptions, and the format of their inputs. This is basically the programming interface that the model writes code against. For example, one team found that requiring the model to use full file paths instead of short ones cut its errors sharply. Small details like this make a real difference.

Two pieces of general advice are worth remembering. First, look for the simplest thing that works, and keep in mind that sometimes the right answer is not an agent at all. Second, keep control of your own prompts, your own context window, and the order in which things happen, instead of handing all of it over to a tool you cannot see inside.

---

## 2. Most failures are harness problems

A common pattern goes like this. An agent does something silly, an engineer takes a screenshot and shares it with a sigh, and everyone decides that the model is bad and they should wait for the next version. This is a trap. Agent failures are usually easy to understand when you look closely, and they usually trace back to the harness. For example, maybe the project has no AGENTS.md file, maybe nothing stops the agent from writing directly to the database, or maybe a 40-step task was given to the agent with no plan.

A more useful question is: **what could I have added to the harness to prevent this?** The answer is almost always something you could build yourself. Some people call the distance between how well a model does in a clean test and how well it does in your messy real workflow the "harness gap." Closing the harness gap is your job, while improving the model is the AI company's job.

---

## 3. A walk through the parts

Every one of these parts is a bit boring, but your whole workflow depends on all of them.

### Files and Git

A model can only work with what fits into its context window, which is its short-term working memory. With access to files, an agent can read big files a piece at a time, save its work to disk, and leave notes for itself. With Git, it also gets checkpoints, the ability to roll back, and a history of every change. The key idea is that the agent forgets, but the files remember.

![An agent that forgets, files that remember, and a list of small commits](images/filesystem-and-git.png)

Git is also how a person stays responsible for code they did not type. Small commits with honest messages are easy to review. One enormous change that nobody can review pushes the review to the worst possible moment.

### The shell and the agent loop

The main loop of an agent is simple: it thinks, uses a tool, looks at the result, and repeats. One design question is whether to give the agent a fixed list of abilities or just give it a shell and let it run commands. Most tools have chosen the shell, because agents turn out to be very good at shell commands, and most coding work is done with command-line tools like git, search, package managers, and test runners anyway. Of course, a shell is also dangerous, which is why the next part exists.

![The think, use a tool, look at the result loop](images/tool-loop.png)

### Sandboxes

Running commands written by an AI directly on your own laptop is risky, and it gets riskier when many agents run at once. A **sandbox** is a closed-off environment that only allows certain commands, has its own separate network, and comes with the tools the agent needs already installed.

![A sandbox with allowed items inside and locked items outside](images/sandbox.png)

The sandbox decides your "blast radius," which means how much damage a mistake or an attack can do. A real case from early 2026 shows why this matters. Someone wrote a bug report with hidden instructions in its title. An automatic triage agent read it, and because the agent was holding publishing passwords inside a wide boundary, the attack ended with a harmful package being published under the project's own name. Everyone who updated the package over the next eight hours or so installed it.

![The steps of the attack from a bug report title to a harmful package](images/prompt-injection.png)

No careless person was needed for this to happen. It only took an agent holding powerful passwords inside a boundary that was too wide. The lesson is simple: an agent that reads text from strangers should never hold publishing passwords. Its boundary should be as small as its job.

A built-in browser can also be surprisingly useful. When an agent can take screenshots, read the page structure, and record performance, it can see its own work. This is how one checking agent noticed that a claim that "performance is fine" was based only on desktop measurements, while the mobile experience was the one that mattered.

### Memory and search

Models do not learn during a session, so all learning has to happen by putting information into the context. Memory based on files is easy to build and easy to check. For example, AGENTS.md is loaded at the start of every session, the agent can edit it, and the next session starts from the new version. A person can open the file and see exactly how the agent became the way it is. A good rule is to make every line earn its place, and some teams keep this file under 60 lines. For information that is newer than the model's training, search tools and connectors that pull live documentation should be turned on by default, because an agent that has to ask for something usually will not bother.

### Tools and connectors

The names, purposes, and input formats of every tool are sent to the model with every single request, so ten focused tools work better than fifty that overlap. Tool descriptions are also trusted text, which creates a security risk. A harmful description on a connected server can give the agent instructions before you type anything. Because of this, you should treat any outside tool you plug in like a software package from a stranger: read it first and lock it to a specific version.

![Three overlapping circles for private data, untrusted content, and a way to send data out](images/dangerous-trio.png)

This connects to a dangerous combination of three things in one place: private data, untrusted content, and a way to send data out. When an agent has all three, an attacker can trick it into leaking your data. Removing at least one of the three makes the attack much harder.

When you think about adding a tool, ask what behavior you actually want and whether a tool is the simplest way to get it. For example, "commit every 20 minutes" is better as a hook, while "look up information in this internal system" is a good job for a tool.

### Skills

A **skill** is a folder that the agent loads only when a task needs it. It contains a workflow, plus any scripts and examples that go with it. Skills are kept separate from AGENTS.md because of something called progressive disclosure. A library of 50 skills costs almost nothing until one of them becomes relevant.

![A shelf of skill folders with one loaded for the current task](images/skills-on-demand.png)

Skills became the main way to reuse work across projects during 2026. A popular public collection of skills covers the whole software process, from defining and planning through building, checking, reviewing, and shipping, and it works across dozens of different agent tools. Its standard for "done" is a good summary of the harness way of thinking: tests passing, the build output, and real runtime data. "It seems right" is never enough.

Reusable skills are also how a harness survives being used on more than one project. Without them, every session starts by teaching the agent your standards all over again. There are two failure modes to watch for: a skill that never gets used is pure cost, and a skill that gets used but does not change anything only looks like coverage.

### Hooks

Hooks are the enforcement layer. They are the difference between "I told the agent to do X" and "the system makes sure X happens." The idea is to decide which parts of your system must never change and enforce those in code, instead of arguing with a model that will try to negotiate.

![Telling the agent compared with a hook that enforces the rule, and three example hooks](images/hooks.png)

For example, a hook can run the type checker after every edit. If the check passes, nothing happens. If it fails, the error goes straight back into the agent's context, and the agent fixes it. Hooks can also block dangerous commands like deleting everything or force-pushing to the main branch, and they can make any action that cannot be undone wait for a clear "go ahead." The principle is that success is silent and failure is loud. Every hook moves a check from "a person might catch this" to "the system catches this every time," which matters more and more as the amount of work grows. A good habit is to keep a "never again" list, and whenever an agent does something you really do not want, ask whether a hook could have stopped it.

### Observability

This is the part that everyone skips at first and then wishes they had at the first failure. At a minimum, you want to record the prompt, the response, the tool calls and their results, how long each step took, and how much each turn cost. Cost should be part of the design from the start. Choosing between a top model and a cheaper one, and choosing how hard the model should think, are harness decisions that you pay for on every run. One advanced approach treats the whole session as a log that only grows, so a crashed agent can pick up where it left off. Even basic structured logs give you most of the value, and the logs from an expensive run become the evidence for your next improvement to the harness.

---

## 4. Every mistake becomes a rule

Every agent mistake should be treated as a permanent signal rather than a funny story. Suppose an agent ships a pull request with a test commented out. The next version of AGENTS.md then says never to comment out tests, a check before each commit searches for skipped tests, and a reviewer agent treats skipped tests as a blocker. This cycle of mistake, rule, and repeat can happen hundreds of times.

![A mistake turning into a rule, a hook, and a reviewer agent](images/mistake-becomes-rule.png)

Here is a real example of how this works. An agent kept adding "retry three times" to a failing test. It had correctly added retries to about 20 tests that really were unreliable, but this one had a real bug that made it fail every single time. The team caught it in review once, then twice, and the third time they realized the problem was the missing rule. One line in AGENTS.md fixed it for good: never add retries to a failing test, and fix the cause instead. This took about 15 minutes and the mistake never came back. Notice that no single layer did this alone. The rulebook, a hook in the test tools, and a reviewer agent each checked independently, so the mistake became hard to repeat.

Two rules keep this from getting out of control. Add a rule only after a real failure, so every line is earned. Remove a rule only when a stronger model makes it unnecessary. This also explains why you cannot just download a good harness. Its shape comes from the history of your own failures, so two teams that start with the same setup will have different harnesses six months later, and that is a good thing.

---

## 5. The Ralph loop

Before agent tools had built-in loops, some developers wrote their own using simple shell scripts. One well-known version is called the **Ralph loop**. Developers mostly used it on personal projects or brand-new codebases, where hitting a wall cost nothing, and avoided using it on large old systems with many real users until the pattern became more reliable.

![The Ralph loop with its three files: the plan, the progress notes, and the rulebook](images/ralph-loop.png)

The basic version is a loop that repeats these steps:

1. Pick the next task from a plan file (for example, `prd.json`).
2. Build a prompt from that task and the notes so far.
3. Start a fresh agent to work on it.
4. Add the results to a progress file (for example, `progress.txt`).
5. Mark the task as done or blocked, and go back to step 1.

The plan file is the plan, the progress file is like a lab notebook, and AGENTS.md is the rulebook. Each round starts fresh and reads its state from disk, so when the agent's memory fills up, the next round starts clean and nothing is lost. The model in round 47 is exactly the same as the model in round 1. It is the files that learned. This design also solves a common problem where agents declare victory when the work is only about 80% done, because the loop never lets the agent stop while the list still has work in it. Agent tools have since added this pattern as a built-in feature.

---

## 6. What we learned about planning ahead

For a while, the most popular approach for serious agent work was "research, plan, implement." The simple version of it broke down when it was used at a larger scale, and the person who made it popular later explained publicly what had gone wrong.

The most important lesson is that a plan you have read is not a plan you have checked, in the same way that code you have read is not code you have seen run. The fix was to keep planning but split it into small phases that can each be checked. This leads to two very different kinds of software factory. At one extreme is the "lights-off" factory, where nobody checks anything. At the other is what some people call a leverage-point factory, where about an hour of alignment at the start lets agents build features two to three times faster while staying close to human quality. That hour of planning is outer-loop work, and it is some of the best-spent time in the whole process.

---

## 7. What a harness cannot fix

Some people believe that with a good enough harness, nobody will ever need to read code again. They do have examples. One company had three engineers ship tens of thousands of lines of code without writing or reviewing any of it. Another built a product of around a million lines with no human review before merging. The creator of one popular coding agent said he had not written code by hand in about eight months, with AI reviewers catching nearly every bug.

The fine print matters, though. These examples involve some of the best engineers in the world working on their own projects. Nobody runs a lights-off factory on software for airplanes, and even the people pushing hardest in this direction name serious risks. One estimate also suggests that about 90% of developers who call themselves "AI-native" are still around level 2 of 5, which is worth remembering before you rate yourself.

There is also a deeper reason the top level does not hold. It is a problem with how models are trained, so no harness can fix it. Models are graded on whether tests pass, and nothing in their training rewards them for keeping a system easy to work with. Your hooks can make sure a test exists, but they cannot make sure the code is worth keeping. A reviewer agent might catch a small bug while missing a bad design choice that you will pay for in three months, which is roughly when agent-built codebases start to become hard to change. Large studies of developers show the same pattern overall, with more code being written but lower quality.

One defense is to use reviewers with different blind spots. Different review tools tend to catch different problems, so it helps to stack several of them, including having a model from one company write the code and a model from another company review it. In the end, though, the final check should stay with a person who actually reads the code.

---

## 8. Harnesses in real products

Different coding tools are built around different ideas. Some are built around the agent loop, while others are built around the code editor. Underneath, however, they use the same parts: hooks, ways to shrink the context when it gets full, connections to outside tools, sandboxes, and session logs. The user interfaces change all the time, but the basic structure stays stable, which is what makes it worth learning.

A newer trend is sometimes called "harness as a service." Instead of only offering access to a model, AI companies now offer developer kits that include the loop, tools, context management, hooks, and a sandbox, which you can then customize. This makes improving a harness much faster, because the work shrinks from "rebuild the whole loop" to "improve the description of this one tool."

![The brain, the hands, and the session as three separate parts](images/brain-hands-session.png)

Many of these newer systems split an agent into three parts:

- The **brain** is the loop that holds the model and decides what to do next.
- The **hands** are the sandboxes and tools that the brain can use, and they are easy to replace.
- The **session** is a log that only grows, recording every step in order.

When these parts are kept separate, a crash is easy to recover from. A new brain simply reads the session log and carries on from the last step. This basic design shows up in the agent platforms of several large companies.

One last piece of advice in this area is to start messy. Building agents well is a process of trying things and improving them, and you cannot improve something that does not exist yet. Your first harness will probably be wrong, and building a rough version in an afternoon is the fastest way to find out which of your assumptions are right.

---

## 9. As models improve, the harness changes shape

Here is an example of how the harness changes over time. When a stronger model came out in early 2026, an old problem disappeared, where the model would wrap up too early when its memory was getting full. The extra parts that had been built to manage this problem were now making things worse, so they were removed. These included a helper agent that watched how full the memory was and another that gathered and merged prompts.

![Parts removed after a model upgrade next to parts added for new kinds of work](images/harness-changes-shape.png)

At the same time, the stronger model made new kinds of tasks possible, and those tasks brought new problems. They needed memory that lasts over several days, three specialized agents working together, and a "circuit breaker" so that a check that should cost $4 could not accidentally turn into a $400 bill. Old parts of the harness were retired, and new parts were added for the new work. In other words, as models get better, the harness keeps changing as it follows the new kinds of work.

---

## Conclusion

An AI agent is a model plus a harness. The model is the engine, but the harness decides whether the agent can act safely, remember what it is doing, and know when it is done. The same model can end up near the bottom or near the top of a benchmark depending only on its harness.

Most agent failures are harness problems, which is good news, because the harness is something you can improve yourself. Files and Git give the agent memory, sandboxes limit the damage, careful tool design keeps it accurate, skills let it reuse good workflows, hooks turn requests into enforced rules, and logs show you what happened. Each real mistake should become a lasting rule, which is why every team ends up with its own harness.

Still, a harness has limits. It can check that a test exists, but it cannot check that the code is worth keeping. That judgment, and the final review, still belong to a person.

---

**Previous:** [Part 2: Finding Where You Stand](../02-finding-where-you-stand/README.md) · **Next:** [Part 4: What the Agent Sees](../04-what-the-agent-sees/README.md) · [Back to all parts](../README.md)
