# Finding Where You Stand

**A technical brief on mapping how you work with AI coding agents**

![Cover picture with a small map and a pin that says you are here](images/cover.png)

*November 2026 · Part 2 of the series. [Back to all parts](../README.md)*

---

## Contents

1. [Introduction](#introduction)
2. [Ladders and what they miss](#1-ladders-and-what-they-miss)
3. [Two separate skills](#2-two-separate-skills)
4. [The map and its five stages](#3-the-map-and-its-five-stages)
5. [Goals and loops](#4-goals-and-loops)
6. [A triage loop in practice](#5-a-triage-loop-in-practice)
7. [Checking work goes with every stage](#6-checking-work-goes-with-every-stage)
8. [Choosing the stage for each task](#7-choosing-the-stage-for-each-task)
9. [One task at five stages](#8-one-task-at-five-stages)
10. [The frontier and its limits](#9-the-frontier-and-its-limits)
11. [How to find yourself on the map](#10-how-to-find-yourself-on-the-map)
12. [Conclusion](#conclusion)

---

## Introduction

In [Part 1](../01-vibe-coding-and-agentic-engineering/README.md), I explained that AI agents have made the inner loop of writing and running code cheap, so most of the real work has moved to the outer loop of reviewing, integrating, testing, and taking responsibility. This part is about a related question: how do you describe where you are in that work?

Several people have tried to answer this with a ladder of levels. One popular ladder has eight levels, from using almost no AI up to building your own system to manage agents. Another has five levels, borrowed from the levels used for self-driving cars, going from smart autocomplete at the bottom to a "lights-off factory" at the top where no person writes or reviews code. Both ladders are useful, and they make the ideas easy to explain. However, both of them put two different things on one line, which makes it look like moving up always means getting better.

In this brief, I describe a map with two directions instead of a ladder with one. I think this gives a more honest picture of where the risk actually is.

---

## 1. Ladders and what they miss

The eight-level ladder is a good example of the problem. Its levels go roughly like this: almost no AI, then one agent in your editor that asks permission for each action, then the same agent with fewer permission prompts, then with no prompts at all, then watching the direction of the work instead of each change, then working from the command line, then running three to five agents in parallel by hand, then ten or more, and finally building your own orchestrator.

![An eight-rung ladder next to a two-axis map](images/ladder-vs-map.png)

If you look closely, the first five levels are all about a single agent. A second agent does not appear until level six. So the bottom five levels are really about how much you trust one worker, while everything about running many agents gets squeezed into the top three. The five-level ladder has the same shape. Its author also estimated that about 90% of developers who call themselves "AI-native" are stuck at level 2 without realizing it. Ladders make the top look like a goal to reach, but most people are actually standing near the bottom.

Ladders are popular because they are easy to communicate. Numbered levels give people a sense of direction. A map gives that up, since nobody can announce that they are "a level 4." What you get in return is a more honest picture of where you are and how much risk you are taking.

---

## 2. Two separate skills

When people talk about "moving up," they are really talking about two separate things:

- **Autonomy per agent** is how far one agent gets on its own before it needs you.
- **Orchestration** is how many agents you run at the same time, and who coordinates them.

The researcher who named vibe coding described the first one as an "autonomy slider." His idea was to build something like a suit that makes a person stronger, rather than a robot that replaces the person, and to slide the control toward more independence only as the AI proves it is reliable.

Being good at one of these does not make you good at the other. For example, one engineer might trust a single agent completely but never manage to run two at once. Another engineer might coordinate five agents while still reading every change they make. A ladder would rank the second person higher, but they are really doing different things. Moving from guiding one agent to coordinating many needs its own direction on the map, and that direction is where the "software factory" lives.

---

## 3. The map and its five stages

If you put autonomy on one axis and orchestration on the other, five stages appear along the diagonal. They are named with verbs, because they describe what you do. Many people move across several of them in a single day.

![A grid with autonomy on one axis, orchestration on the other, and five stages along the diagonal](images/two-axis-map.png)

![A table of the five stages: what you do, what the agents do, your role, and a typical setup](images/five-stages.png)

| Stage | What you do | What the agents do | Your role |
|---|---|---|---|
| **S1 Assist** | Drive every step and approve each action | One agent suggests and edits, asking permission | Author |
| **S2 Pilot** | Hand off a scoped task and stay at the wheel | One agent runs a multi-step task while you watch | Co-pilot and reviewer |
| **S3 Delegate** | Brief a task, walk away, and review the result | One agent runs on its own and returns a pull request | Spec writer and reviewer |
| **S4 Conduct a few** | Coordinate three to five agents by hand | Several agents work on separate slices | Tech lead |
| **S5 Conduct the fleet** | Define outcomes and step in only when needed | Many agents, with coordination partly automated | Factory operator |

A single developer's week can cover most of these. Documentation chores and test checks might run at S3, where you brief the agent and review the result when it comes back. Client work might run at S2, with you watching. Running five agents at once on an ordinary day is S4, and an automatic triage loop that sorts and closes issues on its own is close to S5.

These stages are not the same as the five zones from Part 1. The zones measure how disciplined you are, and the stages measure how the work is organized. You can follow a careful zone 4 process at S2, and plenty of people run a careless zone 1 process at S4 and then wonder why nobody can review the output.

The map also shows that some good places to work are off the diagonal. In the top-left corner, one agent has a lot of freedom and no other agents are running. This works well for a hard bug that you need to dig into deeply. In the bottom-right corner, several agents run at once, but each one is watched closely because each slice of the work matters. This works when the work splits cleanly into parts. Both corners are fine, although the second one reaches its limit quickly, because one person can only pay close attention to a few things at once.

---

## 4. Goals and loops

The autonomy direction becomes easier to understand when you look at two basic building blocks that many agent tools now offer.

![A goal with a finish line and a separate checker, next to a loop that runs on a timer](images/goals-and-loops.png)

A **goal** drives one task until a measurable finish line is reached. A separate checker, which is not the agent doing the work, decides whether the finish line has been met. Examples of goals are "review and close the last 10 issues" or "make this page load 50% faster." Sometimes they work and sometimes they do not, and that is fine, because trying them is cheap when the finish line is written down.

A **loop** runs again and again on a timer, like an alarm. Loops are good for regular work such as checking logs, watching outside systems, or checking a repository on a schedule. The two can also be combined. For example, a loop could check every 24 hours for issues labeled "bug" and then start a goal to fix one until the local tests pass, although a single goal can only hold so much.

Each step toward more autonomy has to be earned in the same way. You need a stopping condition that you can state clearly, and you need a check that does not belong to the agent that did the work. In one real case, a checking agent noticed that a claim that "performance is fine" was based only on desktop measurements, while the mobile experience was the one that really mattered. This is why the agent that makes something should never be the one that grades it.

---

## 5. A triage loop in practice

The orchestration direction is easiest to see in a real example. Imagine a popular open-source project that receives 80 to 90 pull requests a day at its busiest. Nobody can sort that much by hand for very long.

![A triage loop that sorts incoming issues and pull requests, with a person who still merges](images/triage-loop.png)

A scheduled loop can check for new issues and pull requests, summarize how urgent each one is, and automatically close those that break the project's written rules. One example rule is that the project does not accept translations, because the team cannot maintain languages it does not speak. A less obvious but very useful job is cross-referencing. When the maintainer changes part of the code, the loop can list which open issues the change will close and whose work it might affect.

The loop never merges anything. It ranks the maintainer's attention, and the decision to merge stays with the person. This split, where coordination is automated but judgment stays human, is what the upper part of the orchestration direction looks like when it works well.

---

## 6. Checking work goes with every stage

The map leaves out one thing on purpose. Some ladders treat "stop reading the changes" as a step up. On this map, it is not a step at all. Higher autonomy means the agent does more without you, so checking matters more as you go up. At S5, one missed bug can be copied across the whole fleet of agents.

![Five stage boxes sitting on a band labeled verification](images/verification-constant.png)

Verification is also not a third direction on the map. It runs alongside every stage and stays constant, which makes the map hard to cheat. As one engineer put it, the problem is having too many bad pull requests, and the total number matters much less. Getting the plan right before the agent starts makes the work come back closer to correct, which makes review faster.

Real usage data supports this. One AI company studied around 400,000 coding sessions from about 235,000 people. It found that people made about 70% of the planning decisions, while the AI did about 80% of the actual work. In other words, high autonomy in practice means people hand off the doing and keep the judgment.

![Bars showing people make most planning decisions while AI does most of the execution](images/who-does-what.png)

The top-right corner of the map is the software factory. Some teams have publicly worked there. One large company built a product of nearly a million lines of code with no human review before merging, and a smaller company had three engineers ship tens of thousands of lines of code under a rule that humans must not write or review it. These teams did not just turn the autonomy dial all the way up. They removed the checking that goes with it. That kind of failure is quiet, because the thing that was removed is exactly what would have warned them that something was breaking. There is also a deeper problem. AI models are trained to pass tests, and nothing in their training rewards them for keeping a codebase easy to maintain. As a result, agent-built codebases can become hard to change within three to six months, and large studies of developers show more code being produced but lower quality.

---

## 7. Choosing the stage for each task

The stage you work at is a choice that you make for each task, based on the stakes.

![A payments ledger at S1 or S2 next to a low-stakes chore at S4](images/stage-by-stakes.png)

For example, a payments ledger belongs at S1 or S2 even if the ticket says the change is simple, because a quiet error could cost a fortune. On the other hand, a low-stakes chore can run at S4 even if the ticket says it is complex, because failures show up quickly and are cheap to roll back. In general, the amount of freedom should follow who gets hurt if something goes wrong, and it has nothing to do with how technically difficult the task is.

The closest most people should get to the factory corner is work where very little can go wrong, like migrating an old project that has not launched yet. Even then, it is smart to build the checks first. Make the project build, make it pass type checking, and write tests that record how the code currently behaves before letting agents make wide changes. On old projects, "the tests are green" and "the code still does the same thing" are two different claims. If you always use the highest level of autonomy you have ever seen, you are not really choosing at all.

The tools for each stage are also different. At S1 and S2, you work in an interactive session where the agent asks permission, and helper agents can work with their own separate memory. S3 adds "headless" runs, where the agent works without a chat window in its own copy of the code (called a worktree) and comes back with a pull request. S4 means several of these sessions running in separate worktrees while you watch them from one place. S5 adds tools that let agents pass work to each other.

Before these features were built into agent tools, some developers wrote their own loops using simple shell scripts, mostly on personal projects where hitting a wall cost nothing. Later, the tools added the same patterns as built-in features, with stopping conditions and safety rails. This keeps happening, and it teaches two lessons. First, do not spend too much effort building something that the tools are about to offer as a button. Second, people who built a feature by hand understand how it can fail, so they know when to trust the official version and when to be careful with it.

The four habits from Part 1 also behave differently across the map:

![Four cards showing how plan, direct, test, and own change as you move across the map](images/habits-on-the-map.png)

- **Plan** and **Direct** move together. The further you step away from the agent, the more your spec has to carry.
- **Test** turns into lasting tests and reviewer agents. As autonomy goes up, proof moves into tests that run automatically, and as orchestration goes up, those checks run without you being there.
- **Own** never moves. An agent cannot be woken up at 3 a.m. or sit in the meeting after an incident. The danger as you move up is that responsibility quietly gets thinner, with people saying "the system handles that" about something it does not actually handle.

---

## 8. One task at five stages

To make the stages more concrete, here is how the same task looks at each one. The task is to add rate limiting to a public API, which means limiting how many requests one user can send.

![The rate-limiting task described at each of the five stages](images/rate-limit-example.png)

- At **S1**, you talk through different ways of limiting requests, make the decision yourself, and read every edit.
- At **S2**, you hand the scoped task to one agent and watch it work.
- At **S3**, you write a short spec: 100 requests per minute, all public endpoints except the health and docs pages, and an error code 429 when someone goes over the limit. The agent returns a pull request from its own worktree. Tests check that the 101st request is rejected, and a reviewer agent looks over the change.
- At **S4**, this is one of five security tasks running in parallel worktrees, and every agent must pass the same test suite.
- At **S5**, you never put this task on a list at all. Weeks earlier, you defined "resilient to abuse" as a goal, and the system found this change and brought it to you to approve.

---

## 9. The frontier and its limits

Some people are working at the very edge of what is possible. In mid-2026, the creator of one of the most popular coding agents said in an interview that he had not written a line of code by hand in about eight months. On a normal morning he manages a few hundred agents, and on some days thousands, with other AI agents writing the prompts and reviewing the work.

The part that people often skip is that he still uses heavy verification. The checking is now done by test suites and reviewer agents, but he is still able to read any change himself. He also uses this approach on newer, lower-stakes codebases, and he says that systems as critical as space software are still an unsolved problem. Another developer who said he ships code he does not read was a solo founder working on a codebase that he owns completely. If a team copied that approach on a system that earns money and has many users, the result could be a disaster that happens very quickly.

Two other numbers help put this in perspective. Developers use AI in about 60% of their work, but they fully hand over at most about 20% of their tasks. Also, in early 2025, the head of one AI company predicted that AI would be writing 90% of code within months. That did not happen on schedule, and independent estimates put that company's own number closer to half. The general direction is real, but the dates should not be trusted.

At the top, the limit is usually not the number of agents. Many experienced developers find that they can only handle about five agents at once, and the reason is not cost. It is the number of tasks they can keep in mind while still being able to stand behind each merge. Working at a larger scale changes what you watch. Agents review each other, runs only report failures, and your attention moves to the problems that slip through and to overall trends. The way to responsibly run more agents is to build verification that you can trust.

---

## 10. How to find yourself on the map

Two questions place you on the map. How far does your agent get before it needs you? How many agents are running, and who coordinates them?

![Two questions that place you on the map and three that check whether it is safe](images/locate-yourself.png)

Then you should check the first answer with three more questions. How quickly will we know if we are wrong? How cleanly can we undo it? What would prove that we are right? If the answers are "not quickly," "not cleanly," and "we just trust the agent's summary," then you are running without real checks. From the outside, this looks exactly like high autonomy, until something breaks.

Getting aligned before the work starts raises how far you can safely go. One well-known approach to agent work is called research, plan, implement. When it was used at a larger scale, it ran into three problems:

1. **Plans that read well do not always build well.** Reading a plan is not the same as checking it.
2. **Too many instructions.** Models start to lose consistency at around 150 to 200 instructions in one prompt.
3. **A full memory.** An agent doing research can use up about 40% of its context window (its working memory) just getting oriented. A good rule is to keep usage under about 40% and start a fresh session at around 60%.

The fix was to keep the planning but split it into small phases that can each be checked. About an hour of this kind of alignment is what separates a factory that builds two to three times faster at close to human quality from one that builds quickly and wrongly.

Many developers spend most of their time at S2 and S3, use S4 every day to send out several tasks, and use S5 only where a loop has proven itself. Plenty of people who describe themselves as working at S5 are really at S4 with a nice dashboard.

Here are five common ways people misread the map:

![Five cards describing common ways to misread the map](images/misreadings.png)

1. **Treating stages like ranks.** A higher stage is just a different kind of work. Choosing the right stage is what deserves praise.
2. **Copying the experts.** What top engineers do on their own projects shows what is possible. It does not tell you where you should stand.
3. **Counting agents.** What matters is how much coordination is off your plate. Ten agents that you still coordinate by hand are stage 4, whatever the dashboard says.
4. **Checks just for show.** Having a gate does not make you safe. A warning sign is when the agent's summary of its own work replaces the review. Ask for the evidence instead: the changes, the test output, logs, screenshots, and known gaps, and then read the code.
5. **Giving away too much access.** When you get tired of approving every action, it is tempting to give the agent more access than the task needs. Sandboxes, limited folders, lists of allowed commands, and hooks are better boundaries. Turning off permission prompts makes things smoother, but it does not actually give you more safe autonomy.

A useful exercise is to look at your last three tasks with agents. For each one, write down how much autonomy you gave, how much coordination you handed off, and what was at stake. If you find critical work that was handed off without checks you trust, that is the place to worry about most. If you lead a team, compare maps with your teammates. Two engineers who both say they "run agents in parallel" might actually be at S3 and S5, and learning about that difference can be very valuable.

---

## Conclusion

A single ladder hides two separate skills: how much freedom you give one agent, and how many agents you coordinate. Being good at one does not make you good at the other, so a map with two directions gives a more honest picture than a ladder.

The five stages on the map, assist, pilot, delegate, conduct a few, and conduct the fleet, are roles that you pick for each task based on the stakes and on how well you can check the result. Checking the work goes with every stage and should never be skipped, and the agent that makes something should not be the one that grades it. The factory corner is usually reached by removing those checks, and its failures arrive quietly and late.

In the end, the limit is how much output you can honestly stand behind. You raise that limit by making verification cheaper and more trustworthy, because adding more agents does not raise it on its own. The map does not explain how to make checking cheap enough to safely raise autonomy. That is the job of the harness, which is the topic of the next part.

---

**Previous:** [Part 1: Vibe Coding and Agentic Engineering](../01-vibe-coding-and-agentic-engineering/README.md) · **Next:** [Part 3: Inside an AI Agent](../03-inside-an-ai-agent/README.md) · [Back to all parts](../README.md)
