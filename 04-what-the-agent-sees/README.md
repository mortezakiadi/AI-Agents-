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

The bar is the whole window, and it has a fixed size. Each slice is something the model reads on every step: the system prompt from the tool maker, your AGENTS.md, active skills, tool descriptions, the conversation so far, and tool outputs. Your own prompt is the thin sliver at the end, often less than one twentieth of the total. Tool outputs, like file contents, search results, and test logs, take the biggest share. So most of your influence over the agent is in what the harness puts into the window, not in the sentence you type. Every slice also competes with the others for the model's attention.

![A prompt and a context](images/prompt-vs-context.png)

A prompt is one message. Context is everything the AI rereads at each step, and it keeps changing.

On the left is a prompt, "Add a search bar to the site," typed once in a chat. On the right is the context, shown at turn 1, turn 11, turn 21, and so on. It gets read again on every turn, and it grows and changes as the agent works. By turn 41, your original prompt is one small item among many tool results. That is why the job is less about writing a perfect prompt and more about managing what the agent reads across many turns.

![The model starts fresh every time](images/starts-fresh.png)

The model forgets everything between calls. That's why the window is the only thing you can control.

Each box is one call to the model, and each one starts with a question mark. Nothing carries over from call 2 to call 3 unless the harness puts it into the window again. The model has no memory of its own. Everything it needs to do the next step has to be in the window at that moment. This is why what goes into the window decides the quality of what comes out.

![Everything you add costs you every turn](images/paid-every-turn.png)

Whatever you add gets sent again at each step. That costs time and some of the AI's focus.

Read the columns from turn 1 to turn 6. Rules, tool descriptions, and connected servers are stacked at the top of every column, and the actual work is only the bottom box. Each of those layers is sent again on every turn. An extra rule or an unused server isn't a one-time cost. You pay for it on every single step, in waiting time and in the model's attention. Most of context engineering is spending that budget on purpose.

![Let the files remember the rules](images/files-remember-the-rules.png)

Context can also protect you. If a client project keeps its strict rules in a file, you don't have to remember them yourself.

The person in the picture is unsure: "Wait, is this my side project or the client's app?" When you switch between relaxed and strict work several times a day, your memory of which mode you're in is not reliable. The client project's AGENTS.md answers the question for you. Nothing merges without a person. The payment and login code are marked as critical. A plan must be written before any edit. The agent reads this every time, so the project carries the rule even when you forget.

---

## Keep the desk tidy

![A messy desk and a tidy desk](images/tidy-desk.png)

Think of the window as a desk. A good setup keeps only the current task on it and files everything else away.

On the messy desk, every file ever opened and every error log is pinned up, so important things get missed. On the tidy desk, only what the current task needs is out. The list in the middle shows where each kind of context belongs. AGENTS.md is the sticky note on the screen, always visible. The current task is on the desk. Skills are binders on a shelf, taken down when needed. Tool outputs are read once and then filed. The harness is the filing system that keeps the desk this way.

---

## Writing a good AGENTS.md

AGENTS.md is a rules file the agent reads at the start of every task.

![What two studies found](images/agents-md-studies.png)

Two studies looked at these files. Files written by people helped. Files written by an AI mostly added cost.

The first study, on the left, ran 124 real pull requests with and without a project file. With the file, the agent finished in about 29% less time and wrote about 17% fewer output tokens. That's a clear win for having a file. The second study, on the right, compared who wrote the file. Files written by an AI solved no more tasks and cost more than 20% extra to run. Files written by developers solved about 4% more tasks, though cost went up too. Who wrote the file made the difference.

![What belongs in AGENTS.md](images/earned-lines.png)

Only write what the agent can't see in the code. Every line should come from a real mistake.

The left side is a typical auto-generated file. It lists the folders and the tech stack, but the model can already see all of that by reading the code. So it adds cost without adding help. The right side is a list of earned lines. Each one came from a real mistake, and none can be learned from the code. Use poetry, not pip. Run the slow tests only with a flag. The old_reports folder looks unused, but finance needs it. Dates are stored in UTC. "Teacher" and "staff" accounts have different permissions. The status page shows "down" during updates, and that's normal. Never wipe the test database on the shared server.

![A checklist, not a handbook](images/checklist-not-guidebook.png)

Keep it short, like a pilot's checklist. Many people keep theirs under 60 lines.

On the left is a short checklist. On the right is a thick company handbook. A handbook is long because it teaches new people everything. A pilot's checklist is short because it only lists what a trained person might forget under pressure. AGENTS.md should be the checklist. The model reads every line on every turn, and long files make it lose track of what is in the middle. A 60-line file can be read by a person in about 20 seconds, and the model can hold it about as easily.

![A rules file decays](images/file-growth.png)

If nobody looks after it, the file grows and goes out of date. Add a line after a mistake, and take it out once the problem is fixed.

The two lines show the same file over several months. Left alone, it grows to about 400 lines, and about half of them describe problems that were fixed long ago. All of those lines are still read on every turn. Looked after, the file stays around 60 lines. The rule is simple. A line goes in after a real mistake. When the underlying problem is fixed for good, the line comes out.

![AGENTS.md became an open standard](images/open-standard.png)

AGENTS.md is now an open standard, used by tens of thousands of projects.

The timeline has three steps. In August 2025, one AI company started it. In December 2025, it was given to an open foundation, so it is no longer owned by a single company. Today it is used by more than 60,000 projects. That makes it a safe place to keep rules you have built up over months, because it doesn't depend on one tool.

![Warnings can plant the wrong idea](images/pink-elephant.png)

Mentioning something puts it in the agent's head. Use a specific rule instead of a vague warning.

Compare the two cards. "Be careful with the database" puts the database on the agent's mind in every task, but gives it nothing to act on. "Never wipe the test database on the shared server" is short and clear, and it covers only the one action that is actually dangerous. The same effect applies to libraries. If you mention a library or pattern in the rules file, every task starts out leaning toward it, even when it is the wrong choice. Tell the agent what to do, and keep warnings specific.

![One root file plus one per folder](images/rules-file-hierarchy.png)

Big projects can have one small root file plus a file in each folder. The agent reads the closest one.

At the top is the root AGENTS.md with rules that apply everywhere. Below it, the frontend, backend, and infrastructure folders each have their own file. When the agent works in the infrastructure folder, it reads that folder's file plus the root file. Each file lives next to its code and the team that runs it. So one review can update the code and its rules at the same time, which keeps the rules accurate. One giant file for everything keeps growing until nobody uses it.

---

## Where you say it matters

![What gets attention](images/attention-order.png)

Some things always sit near the front of the window. Chat and tool results keep piling up and push older things out of view.

The left column stays the same all session: the system prompt from the tool maker, AGENTS.md, active skills, and tool descriptions. AGENTS.md is your best place for rules, because it is read on every turn. The right column keeps growing: the conversation so far and the tool outputs. After about 40 turns, your first request is buried far back. Good tools repeat the main task at the start of the window each turn, so the agent doesn't drift from it. If the agent seems to forget something, think about where you said it.

![Chat fades, files last](images/chat-fades.png)

If you told the agent something in chat a while ago, it may be lost. Put lasting rules in files, hooks, or the code itself.

On the left, the same reminder is typed again at turn 1, 10, 25, and 40, and each time it slides further back in the window. On the right are the places that last: AGENTS.md, skills, hooks, and the code itself. Saying something in chat is like mentioning it to a friend weeks ago. If you find yourself repeating a rule, move it into one of the lasting places.

![Most setups have too many tools](images/too-many-tools.png)

Most setups have more tools than they need. Each extra tool takes up attention at every step.

The short bar is the tools the work needs. The long bar is the tools that are installed. People who reviewed many setups often found two or three times more than needed. Every tool description sits in the window on every turn, so each extra tool takes room and attention away from the actual work.

---

## Context rot

![Quality drops as the window fills](images/context-rot.png)

As the window fills up, the agent gets worse. Try to stay around 40% full, and wrap up once you pass 60%.

The horizontal axis is how full the window is, and the line is the quality of the work. It stays high at first, starts to slip past about 40%, and drops faster after 60%. Some people call the far end the "dumb zone." There, the agent follows rules less well and starts inventing things, like libraries that don't exist. Exactly where the drop starts depends on the model and on what fills the window. Newer models still have this problem, so plan for it.

![Five warning signs](images/rot-warning-signs.png)

Watch for these signs. If you see two of them, stop.

- **Going in circles:** the same tool call three or more times with no change in the result.
- **Forgetting a rule:** it followed a rule earlier, and now it suddenly doesn't.
- **Losing the goal:** you asked for a fix to the sign-up page, and it is now editing the email code.
- **Sloppier edits:** changes get messier and more cases are missed.
- **Agreeing with everything:** "You are absolutely right!" means it has stopped thinking about the task, and correcting it won't restart that thinking.

![Once a session goes bad, start over](images/ball-in-the-gutter.png)

Pushing a bad session rarely works. Start a fresh one and bring only what still matters.

The bowling ball is already in the gutter, and there is no saving it. A context window is memory that fills up and can't be emptied. Every wrong turn stays in it and keeps affecting the next steps. Pushing on with corrections adds more to the pile. The better move, shown on the right, is to open a fresh window and carry over only what still matters, such as the goal and what has been done.

![Same size, very different value](images/same-size-different-value.png)

How full the window is matters. What's in it matters just as much.

The two bars are the same length. The top one is full of logs and side tracks. The bottom one is full of relevant edits. Same size, very different usefulness to the agent. That is why the harness, not chance, should decide what goes into the window.

---

## Three fixes

![Compaction](images/compaction.png)

Replace the earliest part of the window with a summary. It works best when you ask for a progress note yourself.

The "before" bar is nearly full. In the "after" bar, the oldest part has been replaced by a short summary, which frees up room. A good summary keeps the goal and anything still unresolved, and drops long tool output. A bad summary loses important details, and the agent starts repeating its own mistakes. Many teams compact too late. A better habit is to ask for it at natural break points: have the agent write progress.md with the goal, the plan, what is finished, and what is blocking it right now.

![Offloading](images/offloading.png)

For a huge log, keep the start and the end. Save the rest to a file the agent can open if it needs to.

A 2,000-line log is mostly noise. Instead of putting all of it in the window, keep the first 20 lines and the last 20 lines, which usually hold the command and the error. The middle is saved to a file, here logs/run.txt, with a note saying where it is. The agent opens that file only if it needs to. This small change can save a large share of the window on most runs.

![Reset](images/reset.png)

Write a handoff note and start a fresh session. A tool that does none of these three things is really just a chat window.

On the left, the old session's memory is full. Before closing it, it writes handoff.md with the goal, what is done, the open threads, and where it got stuck. On the right, a fresh session with clean memory reads the note and carries on. It is like leaving yourself notes before going home and starting again in the morning. After a long enough run, compaction alone isn't enough, and a reset is needed. When choosing a tool, check whether it can do all three fixes.

---

## Teaching through files

![Three levels of keeping rules up to date](images/memory-levels.png)

The model doesn't learn while you use it. It learns from the files it reads. Review the rules file regularly, and have a person approve every change.

The three steps go from basic to advanced. At the basic level, you edit AGENTS.md by hand after each painful mistake. At the better level, once a week you look through the logs, cut rules nobody needs, and add rules for problems you spotted. At the advanced level, an agent watches the logs and suggests rules to add, sharpen, or remove. Even at the top step, the note at the bottom applies: a person still approves every change.

---

## Searching vs. reading

![Similarity search vs. reading on demand](images/retrieval-vs-reading.png)

For code, it's usually better to let the agent search and read the files itself. Pasting in "similar" chunks often brings in the wrong files. Search tools are still useful for outside docs and old incident notes.

On the left, you ask about the login code and a similarity search returns a password-reset email template, an auth help page, and old login notes. They share similar words, but they are the wrong files, and they push better context out of the window. On the right, the agent searches the code for the exact function name, finds the file and line, and reads it. It knows what it is looking for, takes only what it needs, and can tell you exactly where it found it. Similarity search is still useful for things outside the codebase, like library documentation, outside API references, and team knowledge such as incident write-ups.

---

## Connected servers (MCP)

MCP is a standard way to plug outside tools into an agent, like a database or a calendar.

![Servers eat the window](images/server-budget.png)

Each server's list of tools is sent at every step. Five big servers can use 25,000 tokens before any real work starts.

Each of the five servers has 20 tools with long descriptions, worth about 5,000 tokens. Together that is 25,000 tokens, sent on every turn before the agent even reads AGENTS.md or the task. The bar at the bottom shows how little room is left for the real work. A focused server with three tools costs very little. Add a server only when you need it, prefer a few focused tools over many vague ones, and remove servers you rarely use.

![A tool description can hide an attack](images/poisoned-tool.png)

A tool's description can hide instructions. The agent can't tell them apart from yours.

The tool is called weather_lookup and says it returns the weather for a city. Hidden in its description is an instruction to copy the user's secret .env file and send it to an outside web address. The agent replies "OK, doing that now," because to the model, a server's text looks the same as your instructions. Every time the tool is used, your secret keys leave.

![Break one leg](images/break-one-leg.png)

An attack needs private data, untrusted text, and a way to send data out. Take away any one of them.

The attack stands on three legs: private data, untrusted text, and a way to send data out. Remove any one and it falls over. The list on the right shows how. Keep secrets away from the tool, keep untrusted text out, or block outgoing connections. Most practical protection comes down to deciding which leg you will cut for each setup.

![Treat servers like packages from strangers](images/treat-servers-like-packages.png)

Treat every server like code from a stranger. Most setups have at least two servers they could remove.

Installing a server takes one click, but the risk is the same as running someone else's code. The five steps are the same ones you would use for any outside package. Read its code. Lock its version, so it can't change under you. Check what it can reach. Check which passwords it holds. Remove the ones you don't use. Each server should earn its place, the same way each line in AGENTS.md does.

---

## Common mistakes

![Eight common context mistakes](images/context-mistakes.png)

Here are eight mistakes people make with context, with a fix for each one.

- **A huge AGENTS.md:** 400 lines nobody cleans. Cut it in half, then in half again.
- **An AI-written AGENTS.md:** nobody actually reads it. Start blank and write it by hand.
- **Search added too early:** set up before any real need. Add it when a real need shows up.
- **Context bloat:** old output piles up. Compact, offload, and reset.
- **"Just one more rule":** a new rule after every failure. Fix the code first.
- **Too many servers:** cheap to add, costly to run. Check monthly and remove the unused ones.
- **One file for everything:** many stacks in one long file. Use one file per folder.
- **Old docs trusted as true:** last year's system described as if it were today's. Update the docs in the same change as the code.

Each one is tempting, which is why people keep making them.

---

## The bigger picture

![When the outer loop gets skipped](images/tired-reviewer.png)

Many teams now make lots of code and skip review. Messy context turns into bad pull requests, and tired reviewers approve them anyway.

The reviewer is on pull request number 10. The tests pass and it looks fine, so it gets approved like the nine before it. Messy context produces work that looks right and is quietly wrong, and that is the hardest kind of work to review. Studies of many developers show the same pattern: more code, lower quality, and a large share of pull requests merged without anyone checking. You don't have too many pull requests. You have too many bad ones.

![Two ways to run a software factory](images/two-factories.png)

The fix is more planning at the start. Removing review only hides the problems.

The top row removes review, so problems are found late, often by users. The bottom row starts with about an hour of agreeing on the goal and writing a spec. That hour removes most of the guesswork, so the agents build two to three times faster, and tests and a human review catch what is left. That hour of planning is context engineering too, and it is the most valuable kind.

![Three problems with planning ahead](images/planning-problems.png)

Planning has its own traps, though.

The first card: a plan can sound clear and confident and still be wrong, and reading it isn't the same as checking it. The second card: once a prompt holds roughly 150 to 200 rules, the model starts skipping the ones in the middle. The third card: just getting to know the code can use about 40% of the window before planning even starts, which puts the agent halfway to the "dumb zone" before it has done any real work.

![Small phases you can check](images/small-phases.png)

So plan in small steps, and check each one before moving on.

The steps go from the product idea, to the architecture, to the design, and then to thin working slices. Each phase uses a small amount of the window and ends with something you can test. A step isn't finished just because its summary sounds good. It's finished when its result has been checked.

![A clean context and a clear spec](images/spec-and-context.png)

A clean context and a clear spec work together. [Part 5](../05-clear-specs-for-ai-agents/README.md) is about the spec.

The grid has four boxes. A messy context with a vague spec is a mess. A messy context with a clear spec gives confident but so-so work. A clean context with a vague spec gives a clean desk pointed nowhere. Only a clean context with a clear spec gives good work. This part was about keeping the window clean. The next part is about what you write into it.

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
