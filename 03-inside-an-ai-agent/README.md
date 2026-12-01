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

On the left, an old assistant can only send back text, like "Here is some text." It can talk, but it can't act. On the right, an agent with a harness does three extra things. It changes files safely, it remembers its work, and it knows when the job is done. Today's models handle the talking well. Those three extra abilities decide whether an agent is actually useful, and none of them comes from the model itself.

![The model and the harness](images/model-plus-harness.png)

You rent the model from an AI company. You build the harness around it.

The dark circle in the middle is the model, the engine. On its own, as the list on the right shows, it only sends back text. It can't open files or run tests, it forgets everything between calls, and it may say a task is done when it isn't. The parts in the dashed ring fill those gaps: tools and actions, memory and context, permissions and a sandbox, tests and gates, recovery, and orchestration. Together they give the model state, tools it can run, feedback loops, and rules that are actually enforced. The model is something you pay for. The ring is something you design.

![Same model, different harness](images/same-model-different-harness.png)

On one test, the same model jumped from near the bottom to near the top. The only thing that changed was the harness.

This comes from a coding benchmark. A team kept the model exactly the same and changed only what was around it: its tools, prompts, checks, and loop. The score went from the low 50s to the mid 60s. That moved the agent from the bottom third of the rankings into the top five. A good harness around a decent model will often beat the very best model with a poor harness.

![The seven parts of a harness](images/harness-parts.png)

A harness has seven main parts. Each one is a bit boring, and each one matters.

- **State and memory:** the system prompt, AGENTS.md, skill files, and prompts for helper agents.
- **Tools:** editing files, running shell commands, searching, fetching web pages, and connecting to services.
- **Where it runs:** a sandbox, a container, or its own copy of the code.
- **Control flow:** the main loop, starting helper agents, and deciding which agent does which job.
- **Enforcement:** hooks, permission gates, and fixed rules written in code.
- **Persistence:** files on disk, Git, and a log of the session.
- **Observability:** logs, traces, and meters for cost and time.

The rest of this part walks through these, one at a time.

![Small tool details matter](images/tool-details-matter.png)

Small details in the tools make a big difference. One team cut errors a lot just by asking for full file paths.

Look at the two calls. On the left, the agent asks to edit "utils.py," but the project has three files with that name, so it may edit the wrong one. On the right, the tool requires the full path, so there is only one possible file. Errors dropped sharply after that single change. Tools are the language the model writes in, so how you name them and what you require matters. An agent is basically a model that keeps using tools in a loop until the job is done, so the tools and the loop are where the craft is.

![Start simple](images/start-simple.png)

Sometimes you don't need an agent at all. Try the simplest option first.

The steps go up from left to right. A simple script is code where you write every step. A workflow is where you wire the steps and the model fills in some parts. An agent is where the model decides the steps itself. Each step up gives more flexibility but is harder to predict and check. Go one step further only when the simpler option is not enough.

---

## When things go wrong

![Don't just blame the model](images/blame-the-harness.png)

When an agent does something silly, people often blame the model. A better question is what you could add to the harness to stop it.

The usual reaction, on the left, is "Bad model. Wait for the next one." That leaves you waiting for someone else's release. The better question, on the right, is "What could I add to the harness to stop this?" The note at the bottom lists typical answers. Maybe there was no AGENTS.md in the project. Maybe nothing checked database writes. Maybe a 40-step task ran with no plan. Agent failures are usually easy to trace, and the fix is usually something you can build yourself.

![The harness gap](images/harness-gap.png)

A model always does better on a clean test than on your real work. Closing that gap is your job.

The top bar is the model's score on a clean benchmark. The shorter bar is how it does on your real, messy project. The space between them is the harness gap. Improving the model is the AI company's job. Closing the gap between the test and your work is yours, and you do it with the parts of the harness.

---

## The parts, one by one

![Files and Git](images/filesystem-and-git.png)

The agent forgets, but files remember. Git also lets a person review small, clear changes.

On the left, the agent has forgotten what it was doing. Files like plan.md, notes.md, and AGENTS.md are how it finds its place again. Files also let it read big inputs a piece at a time, save work to disk instead of holding it in memory, and leave notes for its next session. On the right is Git. A row of small commits, each with a clear message, is easy for a person to check. One giant change is hard to check, so problems slip through. Small commits are how a person stays responsible for code they didn't type.

![The basic agent loop](images/tool-loop.png)

The agent thinks, uses a tool, looks at the result, and repeats. Most agents get a shell, which is powerful and also risky.

Follow the circle: think, use a tool, look at the result, and go around again until the task is done. Instead of giving agents a fixed list of abilities, most tools give them a shell, which is a command line. Coding is mostly shell commands anyway: Git, search, package installs, and test runners. Agents are very good at these. But a shell can also delete files or leak secrets. That risk is what the next picture is about.

![The sandbox](images/sandbox.png)

A sandbox is a closed-off space for the agent. If something goes wrong, the damage stays inside.

Inside the box, the agent has a copy of the code, a short list of allowed commands, its own closed-off network, and the tools it needs. Outside the box are the things it must not touch: the main branch, real user data, passwords and publishing tokens, and the open internet. Risky actions, like deploying or deleting, need a person to say yes first. The size of the box sets how much damage a mistake can do.

![How a hidden instruction became an attack](images/prompt-injection.png)

This really happened in 2026. A bot that reads strangers' text should never hold publishing passwords.

Read the steps from left to right. An attacker wrote a bug report with hidden instructions in its title. An automatic triage agent read the report and followed the instructions. The agent held publishing passwords and had wide access. The result was a harmful package published under the project's own name, installed by everyone who updated in the next eight hours. No careless person was needed anywhere in that chain. The fix is to keep each agent's access as small as its job. Any outside tool you add is like code from a stranger, so look at it first.

![Give the agent eyes](images/agent-with-eyes.png)

A built-in browser lets the agent see its own work. That's how one agent noticed a page was broken on phones.

The two screens show the same page. On the desktop it looks fine. On the phone it is broken. An agent that can only read code would never see that. With a browser built into the harness, the agent can take screenshots, inspect the page, and measure speed. In this case, a checking agent noticed that "it's fast enough" had only been tested on a desktop.

![How file-based memory works](images/memory-file-cycle.png)

The model doesn't learn while you use it. It "remembers" by reading and updating a file like AGENTS.md.

Follow the cycle. A session starts and reads AGENTS.md. The agent learns something new during the work. It writes that into AGENTS.md. The next session reads the new version, and the cycle repeats. The model itself never changes. Only the file does. A nice side effect is that a person can open the file at any time and see why the agent behaves the way it does. Part 4 goes deeper on what belongs in that file.

![A dangerous combination](images/dangerous-trio.png)

Private data, untrusted text, and a way to send data out should never all be in one place.

The three circles overlap in the middle, and the middle is where data gets stolen. Private data means your code, keys, or customer records. Untrusted content means issues, web pages, or tool descriptions written by strangers. A way out means web requests, emails, or publishing a package. If one agent has all three, an attacker can hide an instruction in the untrusted text that sends your private data out. You only need to remove one of the three to break the attack. Remember that tool descriptions count as untrusted text too.

![Too many tools](images/too-many-tools.png)

Every tool's description is sent on every turn. Ten focused tools beat fifty that overlap.

The short bar is the tools the work actually needs. The long bar is the tools that are installed. People who reviewed many setups often found two or three times more tools than needed. Every tool's description is sent to the model on every turn, so each extra tool costs time and attention even when it's never used. Overlapping tools also make the model unsure which one to pick.

![Hook or tool?](images/hook-or-tool.png)

If something must always happen, use a hook. If the agent should choose when to do it, use a tool.

The two examples show the test. "Commit every 20 minutes" must always happen, whatever the agent thinks, so it is a hook. "Look up data in our internal system" is something the agent should decide to do when it needs it, so it is a tool. Before adding a tool, ask what behavior you actually want. A tool might not be the simplest way to get it.

![Skills are loaded only when needed](images/skills-on-demand.png)

Each skill is a folder of how-to steps for one kind of job. The agent opens it only when it needs it.

On the left is the skill library, like binders on a shelf: database migrations, code review, security checks, release steps, and dozens more. They cost nothing while they sit there. On the right, a task arrives: "Add a column to the users table." Only the database migration skill is opened. It holds the steps to follow, a script, and an example test. Rules that apply to every task still belong in AGENTS.md. Watch out for two problems: skills that never get used, and skills that get used but don't change what the agent does.

![A popular collection of skills](images/skills-collection.png)

Skills became the main way to reuse good workflows in 2026.

This public collection covers the whole job, from defining and planning, through building, verifying, and reviewing, to shipping. It has 24 skills, 8 commands, and 4 reviewer roles, and works across more than 70 agent tools. Its idea of "done" is worth copying: the tests pass, the build works, and real data looks right. "Seems right" is never enough. Skills like these also mean you don't have to re-teach your standards at the start of every session.

![Hooks turn requests into rules](images/hooks.png)

Asking an agent to do something is a request. A hook makes it a rule that always runs.

The top row shows the difference. On the left, you told the agent "Please run the type checker," and it might forget. On the right, a hook runs the type checker after every edit. If it passes, nothing happens. If it fails, the error goes straight back to the agent, which fixes it. The three cards below show common hooks. One runs checks after every edit, where success is silent and failure is loud. One blocks dangerous commands, such as deleting everything or force-pushing to the main branch. One makes actions that can't be undone wait for a clear "go ahead." Keep a list of mistakes you never want again, and for each one ask if a hook would have caught it.

![What to record](images/what-to-log.png)

Keep logs from the start. You'll want them the first time something breaks.

The five boxes are the minimum to record on every run: the prompt, the response, the tools used and what they returned, the time for each step, and the cost of each turn. Choosing a top model or a cheaper one, and how hard it should think, are harness choices too. You pay for them on every run, so the logs are how you decide. The logs from an expensive run also show you what to change in the harness next.

---

## Turn each mistake into a fix

![Turn each mistake into a lasting fix](images/mistake-becomes-rule.png)

When the agent makes a mistake, add a rule, a hook, or a check so it can't happen again. Your harness ends up shaped by your own mistakes, which is why you can't just download a good one.

Start with the mistake. An agent keeps adding "retry 3 times" to a test that always fails. Retrying is fine for a test that fails now and then. This test fails every time, so it has a real bug. The fix comes in three layers. A rule in AGENTS.md says a test that always fails needs a real fix, not retries. A check in the test tools flags retries added to tests that always fail. A reviewer agent treats a new retry on a failing test as a blocker. Each layer works on its own, so the mistake becomes very hard to repeat. The whole fix took about 15 minutes. Only add a rule once something has actually gone wrong, and only remove it when a better model no longer needs it.

---

## The Ralph loop

![The Ralph loop](images/ralph-loop.png)

This is a simple loop. Each round starts fresh and reads its progress from files, and it keeps going until the task list is empty.

Follow the circle. Pick the next task from the plan. Build a prompt from the task and the notes. A fresh agent does the work. Write the results to the lab notes. Mark the task done or blocked, and go around again. The three files on the right hold everything: prd.json is the plan, progress.txt is the lab notes from every round, and AGENTS.md is the rulebook. Because each round starts with a fresh agent, a full memory never becomes a problem. The files are what learn, not the model. And because the loop doesn't stop while the list still has work, the agent can't quit at 80% done.

---

## Planning lessons

![Small phases you can check](images/small-phases.png)

A plan that reads well can still build badly. Plan in small steps that you can actually check.

The steps go from the product idea, to the architecture, to the design, and then to thin working slices. Each phase uses a small amount of the agent's memory and ends with something you can test. A plan you have read is not a plan you have checked, in the same way that code you have read is not code you have watched run. A step isn't finished just because its summary sounds good.

![Two ways to run a software factory](images/two-factories.png)

About an hour of planning up front lets agents work faster without losing quality.

The top row is the lights-off factory: a request, agents write the code, it merges with no review, and problems are found late, often by users. The bottom row starts with about an hour of agreeing on the goal and writing a spec. Agents then write the code two to three times faster, tests and a human review catch what is left, and the result ships at close to human quality. The agents are the same in both rows. That hour of planning is some of the best-spent time in the whole process.

---

## What a harness can't fix

![What checks can and cannot see](images/what-checks-cannot-see.png)

Hooks can check that tests exist. They can't tell whether the code is any good. A person has to judge that.

The left column is what an automatic check can confirm: a test exists, the tests pass, and there is no small bug like a missing value. The right column is what only a person can judge. Is this code worth keeping? Is this the right design? Will it hurt us in three months? AI is trained to pass tests, and nothing in its training rewards code that stays easy to change. So a reviewer agent might catch a small bug while missing a bad design that will cost you months later. That is why the final review stays with a person who actually reads the code.

![Stack reviewers](images/stack-reviewers.png)

Different reviewers catch different bugs, so use more than one. The last check should still be a person reading the code.

The four reviewers each catch bugs the others miss. When review tools are compared on the same set of changes, most issues are caught by only one tool, and very few are caught by all of them. That is why stacking reviewers with different blind spots works better than trusting one. A simple version is to let a model from one company write the code and a model from another company review it. All of them feed into the final check, which is a person.

---

## Real tools

![Different tools, same parts](images/same-parts-different-shapes.png)

Different coding tools look different, but they use the same parts underneath.

Some tools are built around the agent loop, where the agent runs and you watch. Others are built around the editor, where you code and the agent helps. They look very different on screen. Underneath, the row at the bottom shows what they share: hooks, shrinking the context when it fills up, connected tools, sandboxes, session logs, and keeping planning separate from doing. Once you know these parts, a new tool is just a new arrangement of familiar pieces.

![Harness kits](images/harness-kits.png)

Kits now give you the basics ready-made. Start with a rough version and improve it.

Before, you had to build everything yourself: first the loop, then the tools, then the memory, then the safety checks. Now, developer kits from the big AI companies come with the loop, tools, context handling, hooks, and a sandbox already built. You start from the kit and improve small things, like the wording of one tool's description. Start messy. Your first version will be wrong, and building it quickly is how you find out what is wrong.

![Brain, hands, and session](images/brain-hands-session.png)

Newer agents split into a brain, hands, and a session log. If the brain crashes, a new one picks up from the log.

The three parts can fail and recover separately. The brain is the loop that holds the model and decides what to do next. The hands are the sandboxes and tools the brain uses, and they are easy to replace. The session is a log that only grows, with every step written down in order. If the brain crashes, a new brain reads the session log and carries on from the last step. The same basic design shows up in several big companies' agent platforms.

---

## The harness keeps changing

![As models improve, the harness changes](images/harness-changes-shape.png)

When models get better, some parts aren't needed anymore. New work then brings new parts.

The left column shows parts that were removed after a model upgrade. One was a helper that watched how full the agent's memory was getting. Another gathered and merged prompts. The new model handled those problems itself. The right column shows parts that were added because the better model made new kinds of work possible. One is memory that lasts over several days. Another is three specialized agents working together. A third is a spending limit, so a cheap check can't turn into a huge bill. The harness doesn't shrink. It follows the work.

![Models and harnesses shape each other](images/trained-with-harnesses.png)

Models are trained inside certain harnesses. That's why the same model can feel different in different tools.

Follow the cycle. A model is trained inside a particular harness. It gets better at the actions that harness asks for. Then the harness gets tuned again for the improved model, and the cycle repeats. That is why one model can feel noticeably better in the tool it was trained with than in another tool. The good news is that once you know the parts, every new tool looks familiar.

![A simple weekly habit](images/weekly-habit.png)

Once a week, pick your biggest problem and add the missing part. Over time, the harness ends up fitting the way you work.

The four steps are simple. Pick the slip that bothered you most this week. Write it down in a few short sentences. Find the missing part. Make the fix and share it with your team. The row at the bottom lists the usual answers: a new rule, a hook, a smaller tool, a skill, a checker agent, a test, or a fresh start. Do this every week for a few months and the harness stops being a black box someone else owns. It becomes your own product.

---

## Summary

- Model + harness = agent. The harness makes most of the difference.
- When something goes wrong, ask what the harness was missing.
- Files and Git, a sandbox, few tools, hooks, and logs are the key parts.
- Turn every mistake into a rule, a hook, or a check.
- A harness can't tell whether code is any good. A person does that.

---

**Previous:** [Part 2: Finding Where You Stand](../02-finding-where-you-stand/README.md) · **Next:** [Part 4: What the Agent Sees](../04-what-the-agent-sees/README.md) · [All parts](../README.md)
