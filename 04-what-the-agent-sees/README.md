# What the Agent Sees

**A technical brief on context engineering**

![Cover picture showing a context window where the typed prompt is only a thin slice](images/cover.png)

*November 2026 · Part 4 of the series. [Back to all parts](../README.md)*

---

## Contents

1. [Introduction](#introduction)
2. [From prompts to context](#1-from-prompts-to-context)
3. [Writing a good AGENTS.md](#2-writing-a-good-agentsmd)
4. [Not everything gets equal attention](#3-not-everything-gets-equal-attention)
5. [Context rot](#4-context-rot)
6. [Three ways to fight context rot](#5-three-ways-to-fight-context-rot)
7. [Teaching the agent through files](#6-teaching-the-agent-through-files)
8. [Looking things up versus reading on demand](#7-looking-things-up-versus-reading-on-demand)
9. [Conclusion](#conclusion)

---

## Introduction

When you work with a coding agent, the request you type is usually less than 5% of what the model actually reads. This brief is about the other 95%.

For a couple of years, people called this kind of work "prompt engineering." The name suggested that there was a magic phrase waiting to be found, and job listings and conference talks went looking for it. Looking back, that name described an early stage that we have now moved past.

Working with an agent is different from typing one message into a chat. You are really managing the working memory of a system over many turns. That memory includes your request, the system prompt, the AGENTS.md file, and all the tool outputs from the last 40 steps. These are all different slices of memory, and they all compete for a limited amount of the model's attention.

![The context window split into slices, with tool outputs as the largest and the typed prompt as a thin sliver](images/context-window.png)

**Context engineering** means deciding what goes into the agent's context window, when it shows up, how often it is refreshed, and when it is removed. When it is done well, a smaller model in a carefully managed harness can beat a top model running without care. When it is done badly, even the strongest model can talk itself into using an outdated library. Underneath all of this is a simple cost: every tool description, connected server, and rule you add is paid for on every single turn, both in time and in the model's attention. Most of the skill here is spending that budget carefully.

This connects back to the outer loop from [Part 1](../01-vibe-coding-and-agentic-engineering/README.md). A messy context produces confident work that looks fine but is quietly wrong, and that is the most expensive kind of work you can hand to a reviewer. This means context is much more than tidying up, because it decides how much of your day the outer loop will cost.

Context also protects you from your own habits. For example, a developer who works on both low-risk side projects and a client's production system might switch between them several times a day. Their memory of which mode they are in is the least reliable part of the whole system. If the client's project has a strict rules file that forbids unattended merges and names the most important code paths, the context carries that rule so the person does not have to remember it.

---

## 1. From prompts to context

A **prompt** belongs to a chat. It is something you type once. **Context** belongs to an agent run. It is what the model reads on every turn of a long run, and it keeps changing underneath the agent as the work goes on.

![A single typed prompt next to a stack of context snapshots from many turns](images/prompt-vs-context.png)

The term "context engineering" was not invented by one person. It came together among people who build agents over a few weeks in mid-2025, as several well-known engineers and company leaders started using it at about the same time. One popular definition describes it as the art and science of filling the context window with just the right information for the next step. The words came together because everyone was running into the same problem.

The basic reason it matters is that each call to the model is stateless. Nothing is remembered between calls, so everything the model needs has to be in the input every time. As one engineer put it, the contents of the context window are the only lever you have to change the quality of the output.

A helpful way to picture this is a desk. Imagine piling every file you have ever opened onto your desk and pinning every error log to your screen. You would start missing things. An experienced engineer's desk is mostly empty: the current task, the relevant documents, a notepad, and a coffee mug. Everything else is filed away.

![A messy desk covered in papers next to a tidy desk where each item has its place](images/tidy-desk.png)

The harness is the agent's filing system. AGENTS.md is the sticky note on the screen, skills are binders on a nearby shelf, and tool outputs are printouts that get read once and then filed. Arranging these things well is real work with a big payoff. The rest of this brief goes through the main pieces, starting with AGENTS.md, because that is where teams usually go wrong first.

---

## 2. Writing a good AGENTS.md

A common first step on a new project is to run a command that makes the agent scan the code and write an AGENTS.md file automatically. The file describes the folder structure and the technologies used. It looks polished, you save it, and it feels good. The question is whether it actually helps.

Two studies give an interesting answer. In the first, researchers ran 124 real pull requests through an agent with and without an AGENTS.md file. With the file, the agent finished about 29% faster and used about 17% fewer output tokens. That is a clear win. In the second study, researchers tested agents on many coding tasks. Files written automatically by an AI did not help the agent solve more tasks, and they made each run cost more than 20% more. Files written by developers helped the agent solve about 4% more tasks, although the cost still went up.

![Results from two studies about AGENTS.md files](images/agents-md-studies.png)

The two results make sense together. An automatically written file mostly repeats what the model can already figure out by reading the code, so it adds cost without adding useful information. A file written by a person contains things that are not in the code, such as tricky tool behavior, conventions that are not obvious, and the reason an ugly folder cannot be deleted. If the codebase is already clear, giving the agent the same information twice just adds noise.

The file also became more official during this time. AGENTS.md started as one company's convention in August 2025, and in December 2025 it was handed over to an open foundation along with some other agent standards, with most of the big AI and cloud companies as members. A format that is managed in the open and used by more than 60,000 projects is a safer place to store a year of hard-won knowledge than one company's private format. So the real question is what deserves a line in the file.

### Keep it short

Many experienced developers keep their AGENTS.md files under about 60 lines. The reason is mechanical. Every line is included in the system prompt on every turn, and all the lines compete for attention. Research from 2024 showed that models have trouble with information in the middle of long prompts, and other work showed that longer context makes performance worse in general. A 60-line file can be read by a person in 20 seconds, and a model can hold it just as easily.

### Every line should be earned

Each line should come from something that actually went wrong. If the agent commented out a flaky test this week, the file gains "never comment out tests, delete or fix them." If it used pip on a project that uses uv, the file gains "use uv for package management." If it imported code from an old folder, the file gains "do not import from legacy/." When the underlying problem is fixed for good, the line comes out again.

![The auto-generated file compared with lines earned from real mistakes](images/earned-lines.png)

Here is an example of what a good file might contain, taken from a real project with the names changed. None of it describes the folder structure, and none of it can be seen in the code:

- Use pnpm, never npm.
- Run tests with `--silent` so test data is not printed.
- The auth middleware is custom. Do not refactor it.
- `legacy/` is old, but three services still import it. Do not delete it.
- The roles "admin" and "super_admin" are not the same thing.
- `/healthz` returns 503 during deploys on purpose.

A client's project might also include rules about risk, such as no merges without a person, a list of the payment and login code paths that must be handled with care, and a requirement to write a plan before making edits. On a personal project these lines would just be extra weight, but on client work they make it safe to switch between very different kinds of work in the same day.

If nobody looks after the file, it decays. Six months of neglect can produce a 400-line file where half of the lines describe problems that were solved long ago, and you pay for all of them on every turn.

![A chart where a neglected rules file grows to 400 lines while a maintained one stays near 60](images/file-growth.png)

A good comparison is a pilot's checklist and a company style guide. A checklist is short because it only lists what you might forget under pressure, and it assumes you are already skilled. A style guide is long because it teaches new people things the team has already agreed on. AGENTS.md should be the checklist. There is no point explaining the codebase, because the model can read the code. What it cannot search for is the knowledge that only lives in people's heads, and that is what belongs in the file.

### Be careful with warnings

Mentioning something in AGENTS.md can plant an idea. For example, if the file mentions a certain library, every task starts out leaning toward that library, even when it is the wrong choice. Vague warnings like "be careful with X" have the same cost, because every mention makes the model more likely to think about the thing. It is better to tell the agent what to do than to warn it about what to avoid. When you really do need a warning, make it specific and limited. "Never run migrate:reset against staging" earns its place, while "be careful with migrations" adds nothing useful.

![A vague warning compared with a specific rule](images/pink-elephant.png)

### Use more than one file in big projects

A single file is not enough for a large codebase where the frontend, backend, and infrastructure teams follow different conventions. A pattern that works well is a small root file for rules that apply everywhere, plus smaller files inside each folder, with the agent reading the file closest to where it is working.

![A root AGENTS.md with separate files for frontend, backend, and infrastructure](images/rules-file-hierarchy.png)

Each file stays short enough to hold in mind, and each one lives next to the code and the people who own it. This means a single code review can update both the code and its rules at the same time, which is how the rules stay true. A single giant file just keeps growing until people stop using it.

---

## 3. Not everything gets equal attention

On every turn, the agent reads several slices of context, and they do not all carry the same weight. Roughly in order, they are the system prompt (set by the harness), AGENTS.md (loaded every turn and the most valuable place you can edit), active skills, tool descriptions (including every connected server), the conversation so far, and tool outputs, which usually make up most of the tokens in a real run.

![Four slices that stay the same and two that keep growing](images/attention-order.png)

The first four stay the same during a session. The last two keep growing with no limit. A line in AGENTS.md gets read many times during a run, while a tool output gets read once and then buried. By turn 40, the original request has scrolled away into the noise, and an agent that has been working for a long time will drift away from its goal unless the harness keeps the goal in view. A harness that copies the task brief to the top of the context on every turn works better than one that lets it scroll away.

This means that where you put information matters as much as what the information says. If you ever think "I already told the agent that," check where you told it. Telling an agent something in chat is like mentioning something to a coworker on a Tuesday three weeks ago. The lasting places are AGENTS.md, skills, hooks, and the code itself, while anything said only in the conversation fades over time.

It is also easy to add too many tools. People who have reviewed many agent setups found that the number of tools tends to grow until setups have two or three times more tools than they need. Every tool description is a cost you pay on every turn.

---

## 4. Context rot

**Context rot** is the name for something you can actually measure. As the context window fills up, the model gets worse at following instructions and finishing tasks. Exactly where the drop happens depends on the model and on what is in the window. Some engineers call the far side of that drop the "dumb zone."

![A chart where work quality drops as the context window fills, with green, amber, and red zones](images/context-rot.png)

For long-running work, it helps to watch how full the window is. A good target is to stay around 40% on any given turn, and to treat anything over 60% as a signal to wrap up. Past that point, the model's memory of earlier details gets worse and it starts inventing libraries that do not exist. Research supports this, and almost every team that runs agents reports the same pattern: short runs go great, and long runs get weird.

Some models have also had their own quirks. One model, for example, used to wrap up its work too early whenever it sensed that it was running out of room. Later training mostly fixed that, but the basic drop in quality still applies to every model, so it is better to plan for it than to hope a newer model has solved it.

Here are some signs that a session has gone past the point of no return:

![Five warning signs that a session has gone bad](images/rot-warning-signs.png)

1. The same tool call is repeated three or more times with no change in the result.
2. A rule the agent followed earlier is suddenly broken, like using pip instead of uv.
3. The agent loses its goal. It was asked to fix the login middleware, but now it is working on the logging library.
4. Its edits get sloppier and it misses more cases.
5. It starts agreeing with everything. If the agent keeps saying "You are absolutely right!", it has usually stopped thinking about the task, and correcting it will not get it back on track.

Two of these signs in one session is enough evidence. The wrong response is to keep pushing. One way to understand why is to think of the context as memory that gets used up and is never given back. Everything that goes into the window stays there, and the only way to clear it is to start a brand-new window. Every wrong turn stays in memory and adds to the problem. As one engineer put it, once a bowling ball is in the gutter, there is no saving it. The right move is to open a fresh window and carry forward only the information that deserves to survive.

A related problem has nothing to do with how full the window is. Two windows of the same size can carry very different amounts of useful information. A long record full of logs and side tracks is much worse than a record of the same length full of relevant edits. This is why the harness, not luck, should decide what the agent gets to see.

---

## 5. Three ways to fight context rot

There are three common techniques for fighting context rot, and most serious agent tools use all of them.

![Three cards describing compaction, offloading, and reset](images/three-fixes.png)

**Compaction.** When the window is close to full, the harness summarizes the oldest part of it and replaces it with the summary. A good summary keeps the goal and anything that is still unresolved, and drops long tool outputs. This can make a run last several times longer. A bad summary loses important information, and the agent starts repeating its old mistakes. Most teams compact too late and too much at once. A better habit is to compact on purpose and often, at natural stopping points, by asking the agent to write its progress to a file. For example:

> Write everything we did so far to progress.md. Make sure to note the end goal, the approach we are taking, the steps we have done so far, and the current failure we are working on.

A note written on purpose works better than an automatic summary, in the same way that a handwritten handoff note is better than a dump of a whole chat history.

**Offloading tool outputs.** A 2,000-line log or a huge data file is mostly noise compared to its length. A good harness keeps the beginning and the end in the context, replaces the middle with a pointer to a file on disk, and lets the agent read the full file only when it needs to. This is a small change, but it saves a large share of most token budgets.

**Resets.** After a long enough run, compaction is not enough anymore. The harness writes a handoff file that includes the goal, the work done, the open threads, and the question the agent was stuck on. Then it closes the session, and a fresh session reads the file and picks up from there, like an engineer who leaves for the night and starts again the next morning from her own notes. The Ralph loop from [Part 3](../03-inside-an-ai-agent/README.md) takes this idea as far as it goes, since every round starts with a fresh window.

These techniques also save money. A run that reaches a very large size through a couple of planned compactions is usually both cheaper and better than one long window that nobody managed, because the more you put into a single window, the worse it performs. When you choose an agent tool, it is worth asking whether it uses all three techniques. A tool that uses none of them is really just a chat window pretending to be an agent.

---

## 6. Teaching the agent through files

The deeper goal of context engineering is real memory. A model's weights do not change while you use it, so the only way to teach it is through the files it reads, such as AGENTS.md, skills, project notes, and summarized logs. The file system is the only place where anything lasts, so anything you want the agent to remember has to end up on disk.

A good way to think about AGENTS.md is as a rolling rulebook. When an agent makes a mistake, ask where on disk the next agent needs to read about it. There is always an answer. Sometimes it is the rulebook, and sometimes it is a skill, a code comment, or a hook.

![Three levels of keeping the rulebook up to date, from manual edits to an agent that suggests changes](images/memory-levels.png)

There are three levels of doing this:

1. **Basic:** edit the file by hand after every painful mistake.
2. **Better:** hold a regular review, for example once a week, where you read the run logs, remove rules that are not being used, and add rules for the problems you found.
3. **Advanced:** have an agent maintain the rulebook. It watches the session logs for rules that are always followed without being needed (which could be removed), rules that keep getting broken (which could be made clearer), and repeated problems that no rule covers yet (which could be added).

Research is pushing toward the advanced version. One 2026 study treated context as a playbook that keeps improving, maintained by a team of three AI roles that generate, reflect on, and organize the rules, and it reported about a 12% improvement over fixed context on agent benchmarks. Other teams have used one model to suggest changes to a rules file and another model to rank those changes. The bigger lesson is that people are starting to automate the writing of rulebooks at all, and that a rules file nobody touches will rot.

Still, it is risky to let an automated system rewrite AGENTS.md on its own. A safer approach is to let it suggest additions and deletions and then read them yourself before accepting them. Even when a machine writes the draft, a person should own the final decision.

---

## 7. Looking things up versus reading on demand

For a while, the standard answer to "how do we give the agent context?" was a technique called retrieval-augmented generation, or RAG. The idea is to turn every file into a list of numbers that represents its meaning, search for the pieces that seem most similar to the question, and paste those pieces into the prompt. For code, this was the wrong default in most cases, for a few reasons.

![Similarity search returning the wrong files compared with an agent searching and reading for itself](images/retrieval-vs-reading.png)

First, it often found the wrong things. Code is not like normal writing, and searching by similar meaning picks up false matches. If you ask about the authentication middleware, you might get the password-reset email templates, because both talk about "auth." Second, the pieces it found pushed out better context. Six chunks chosen by an algorithm used up space that could have gone to something you knew was relevant. Third, the agent could simply have read the code itself. A strong model with a search tool and access to the files can find its way around a codebase more precisely than similarity search can. It knows what it is looking for, and it can tell you exactly where it found it.

Because of this, "read on demand" has mostly replaced heavy use of RAG for code. The agent gets fast tools for searching and reading files, and it pulls in only what it needs, which lets it manage its own context budget. At least one popular coding agent changed its search in exactly this way, from a pre-built index to a simple text search tool, and the simpler approach worked better as models got smarter. When the model is capable, give it good navigation tools and let it do the work.

Retrieval still has real uses outside the codebase. It works well for large documentation sources, references for outside APIs, specifications the model was not trained on, and team knowledge like incident write-ups and design discussions. For example, when starting work on an unfamiliar codebase, it helps to use a tool that pulls live library documentation and a tool that turns a whole repository into a single file the agent can survey.

---

## Conclusion

When you work with an agent, the prompt you type is only a small part of what the model reads. Most of the context comes from the harness, which makes context engineering, deciding what goes into the window and when, one of the most important skills in agent work.

A good AGENTS.md file is short and written by a person, and every line in it should come from a real mistake and describe something the code cannot show. Where information is placed matters as much as what it says, because the rules file is read on every turn while chat messages quickly fade. As the context window fills up, quality drops, so it helps to stay around 40% full, watch for warning signs, and use compaction, offloading, and resets instead of pushing a broken session forward.

Over time, the files an agent reads are how it learns, so the rulebook should be reviewed and kept up to date, with a person approving each change. For code, letting the agent search and read for itself usually works better than pasting in chunks found by similarity search. In short, the agent can only be as good as what it sees, and deciding what it sees is our job.

---

**Previous:** [Part 3: Inside an AI Agent](../03-inside-an-ai-agent/README.md) · **Next:** [Part 5: Clear Specs, Better Code](../05-clear-specs-for-ai-agents/README.md) · [Back to all parts](../README.md)
