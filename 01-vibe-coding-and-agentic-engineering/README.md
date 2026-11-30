# Vibe Coding and Agentic Engineering

**A technical brief on matching your care to the risk when you work with AI coding agents**

![Cover picture showing a scale from throwaway scripts to apps with real users and money](images/cover.png)

*November 2026 · Part 1 of the series. [Back to all parts](../README.md)*

---

## Contents

1. [Introduction](#introduction)
2. [What "vibe coding" really means](#1-what-vibe-coding-really-means)
3. [One name for two different things](#2-one-name-for-two-different-things)
4. [The five zones](#3-the-five-zones)
5. [The inner loop and the outer loop](#4-the-inner-loop-and-the-outer-loop)
6. [How far can automation go?](#5-how-far-can-automation-go)
7. [Giving the careful approach a name](#6-giving-the-careful-approach-a-name)
8. [The four habits: plan, direct, test, own](#7-the-four-habits-plan-direct-test-own)
9. [Three generations of tools](#8-three-generations-of-tools)
10. [Who benefits and who is at risk](#9-who-benefits-and-who-is-at-risk)
11. [What a working day looks like](#10-what-a-working-day-looks-like)
12. [Matching freedom to what you can check](#11-matching-freedom-to-what-you-can-check)
13. [Conclusion](#conclusion)

---

## Introduction

A few years ago, people mostly wanted to know whether an AI agent could write code that works. Today we know that it can. The harder question now is what happens after the agent writes the code. Someone still has to review it, fit it into the rest of the project, ship it, and fix it when it breaks, and someone has to be responsible for all of that.

Developers who use agents a lot often run several of them at once. Some tasks can be handed over completely because the goal and the limits are clear. Other tasks need close watching, especially anything that touches logins, security, or money. Deciding when to hand work over and when to stay close is the main topic of this brief.

In this brief, I explain what "vibe coding" is and what it is not, describe the range of ways people work with agents, and explain why most of the pressure has moved to the part of the work that happens after the code is written. I also describe the more careful approach that people now call "agentic engineering," and the habits that go with it.

One note before starting: AI tools change very quickly, so I have tried to focus on ideas that should still be true after today's tools are replaced. When I mention a number or a type of product, it is only an example of a pattern.

---

## 1. What "vibe coding" really means

The term "vibe coding" was created by the AI researcher Andrej Karpathy in a social media post in February 2025. He described a way of working where you let the AI do everything, accept all of its changes without reading them, and paste error messages back to it until things work. He also said this was fine for throwaway weekend projects.

Two parts of that description were mostly forgotten as the term spread. The first is that in vibe coding, you do not read the diff, which is the list of changes the AI made to the code. The second is that it was meant for disposable software, like a quick experiment that nobody will depend on.

Used this way, vibe coding is a reasonable choice. For example, if a project has not launched yet and has no users, a mistake costs very little, so accepting many changes quickly without reading each one can make sense. A client's app that handles payments is the opposite. There, every change needs to be read, nothing should be merged without a person approving it, and the work should happen in small steps. The same developer might use the same tool for both kinds of work in the same week. The only real difference between them is how much is at stake.

![Comparison of a low-stakes side project and a high-stakes payment app](images/same-tool-different-stakes.png)

The problem with vibe coding shows up later. It can look like real engineering until about a week afterward, when something breaks and nobody understands the code. The AI has no memory of writing it, and the person never read it. Another risk is that habits carry over. If someone spends the morning accepting every green test result on a low-risk project, they might keep doing the same thing in the afternoon on a project that handles money. A good way to prevent this is to put the safety rules in the project's settings and automatic checks, so that safety does not depend on a person remembering which kind of work they are doing.

---

## 2. One name for two different things

Over time, the word "vibe coding" started being used for two workflows that look the same from far away but are very different up close. In the first, there is no plan, no review, no tests, and no owner. In the second, an experienced engineer uses an agent on a real product but still plans the work, reviews the changes, runs tests, and takes responsibility. People called both of these vibe coding, and the confusion caused real harm. Some people lost their jobs over careless AI work, while some company leaders became afraid of using agents at all.

![The same AI agent used carelessly and carefully](images/two-workflows.png)

Several well-known engineers suggested other names for the careful version, such as "vibe engineering" or "augmented coding." The idea behind these names is about responsibility. If you do not care about the code, you are vibe coding. If you still care about the code's quality and structure while the agent does most of the typing, you are doing something else. One experienced programmer described the change this way: most of his old skills suddenly seemed much less valuable, but the few that remained, like judgment and design, had become far more powerful.

---

## 3. The five zones

It helps to think of AI-assisted work as a range. At one end, you apply no engineering discipline at all to what the agent produces. At the other end, you apply all of it. Most people move along this range many times a day, and that is fine. The mistake is ending up in the wrong place for the task in front of you.

![The five zones from pure vibe coding to the fleet](images/five-zones.png)

The range can be split into five rough zones:

- **Zone 1, pure vibe coding.** You prompt, accept, run, and repeat. There is no spec, no review, no tests, and no owner. This is fine for throwaway scripts but wrong for anything with real users or money behind it.
- **Zone 2, assisted vibe coding.** This is mostly the same, but you glance at the changes and push back when something looks clearly wrong.
- **Zone 3, where most professionals sit.** You have a rough plan in your head, look at the changes reasonably carefully, and have some tests, but not enough. This is good enough for internal tools, but not for places where a hidden bug could hurt people.
- **Zone 4, full agentic engineering.** You write a spec first, review every serious change, make sure tests must pass before code can be merged, and have a clear owner.
- **Zone 5, the fleet.** This is zone 4 with many agents working in parallel and checking each other, with reviewer agents handling much of the review.

The most dangerous situation is when someone works in zone 3 but honestly believes they are in zone 4. The code looks clean and the tests pass, but there is no real spec behind it. Everything seems fine until something breaks in production and the team realizes that nobody really knew what was shipped.

---

## 4. The inner loop and the outer loop

A useful way to think about software work is as two loops, one inside the other.

The **inner loop** is the small, fast cycle of writing code, running it, and adjusting it. The **outer loop** is the bigger cycle around it. It includes deciding what to build, reviewing the code, integrating it with the rest of the project, shipping it, watching how it behaves in production, and responding to problems that users find.

![The inner loop of write, run, adjust inside the larger outer loop](images/inner-outer-loop.png)

AI agents became good at the inner loop first. Writing and running code now takes minutes. Because of this, the pressure moved to the outer loop: review, integration, testing, and responsibility. These are the parts that a person used to handle one pull request at a time, and they now take up most of a developer's time.

Teams have started to use agents in the outer loop too, but carefully. For example, a popular open-source project might receive dozens of pull requests every day, which is far more than one person can sort by hand. An agent loop can run on a schedule, check for new issues, summarize how urgent each one is, and automatically close pull requests that break a clear written rule. A good example of such a rule is "we do not accept translations," because the team cannot maintain languages it does not speak. The important detail is that the loop never merges anything. It only sorts the work so that the person knows where to look, and the decision to merge stays with the person.

---

## 5. How far can automation go?

If you keep handing more work to agents, you eventually reach what people call a "lights-off" or "dark" software factory. The name comes from factories that run with the lights off because no people work inside them. One popular way of describing this uses levels like the ones used for self-driving cars, from level 0 (basically smart autocomplete) up to level 5 (the lights-off factory, where no person writes or reads the code).

![Six levels of automation from autocomplete to the lights-off factory](images/automation-levels.png)

One estimate suggests that about 90% of developers who call themselves "AI-native" are actually around level 2. In other words, the top of the ladder is talked about much more than it is actually practiced.

Some teams have publicly tried the top level. One large company reported building an internal product of around a million lines of code with no human review before merging, using an enormous amount of AI processing every day. A smaller company ran a factory where three engineers shipped tens of thousands of lines of production code under a rule that humans must not write or review code, spending around $1,000 worth of AI usage per engineer per day.

Wider data suggests we should be careful about copying them. Studies that track large numbers of developers have found that when teams use more AI, they produce more code, but its quality goes down, and the gap gets bigger as use increases. One explanation is that AI models are trained mostly to pass tests, and nothing in that training rewards them for keeping a codebase clean and easy to maintain. This means the real bottleneck today is review. As one engineer put it, the trouble comes from the number of bad pull requests, and the total number matters much less.

The lights-off factories reached the top level by removing review and checking. The trouble is that review and checking are exactly what would have warned them that something was going wrong, so they find out about problems late. A different approach, sometimes called a **leverage-point factory**, spends about an hour up front getting everyone aligned on a clear plan. With that alignment, agents can build the feature two to three times faster while keeping close to human quality. Both factories use the same agents, and the real difference between them is how much care goes into the outer loop.

![The lights-off factory and the leverage-point factory side by side](images/two-factories.png)

---

## 6. Giving the careful approach a name

Names matter, because people tend to treat something with a casual name casually. In February 2026, exactly one year after the original vibe coding post, the same researcher suggested a new name: **agentic engineering**. "Agentic" means that most of the time you are not writing the code yourself but directing agents and overseeing their work. "Engineering" means that there is real skill and knowledge involved in doing this well.

I think this name works because it describes what actually happens, and because it sounds like a real profession that a company can hire for. Saying "we do agentic engineering here" should mean the same kind of thing as saying "we do test-driven development." It means a spec was written, the changes were reviewed, and real tests stand behind the work.

---

## 7. The four habits: plan, direct, test, own

Agentic engineering rests on four simple habits. They help each other when they are all present, and they tend to fail together when one is missing. When an agent ships an expensive mess instead of working code, the cause can usually be traced to one of these four.

![Four pillars named plan, direct, test, and own, holding up working code you can trust](images/four-habits.png)

**Plan.** Write a spec before you prompt, even if it is short. About an hour of alignment at the start can turn a six-hour review into a twenty-minute one. A good rule is not to prompt an agent until you can write a full paragraph about what you are asking for. (Part 5 of this series covers specs in detail.)

**Direct.** Break work into clearly scoped tasks, then review the changes as carefully as you would review a pull request from a senior teammate. Some work, like documentation and adding test coverage, can be handed over freely. Complex problems need to be watched. Anything that touches logins, security, or money needs to be watched closely, no matter how good the spec is.

**Test.** Tests are the wall that everything else leans on. You should write or at least review the tests yourself, so that the agent cannot game its own scoreboard. A very useful habit is to never let the agent that did the work decide whether the work is good. Instead, one agent writes the code and a separate agent checks it. In one real case, a checking agent noticed that a claim that "performance is fine" was based only on desktop measurements, while the mobile experience was the one that actually mattered. Being confident about one part of a problem does not tell you anything about the other parts.

**Own.** Keep the codebase protected by automatic checks (often called CI, for continuous integration) and by a team that is responsible for it. The final decision about what ships has to stay with a person. An agent has no reputation to protect, and nobody can call it at 3 a.m. when something breaks. For example, an agent might research what competing products offer and write code for the missing features. Everything might pass the tests, but when a person actually reads the changes, they might realize that the new features would make the product more confusing for very little benefit. In that case, the task was handed to the agent, but the judgment should not have been.

If you are starting from nothing, it makes sense to build these habits in reverse order. First set up tests and automatic checks, then make ownership clear, then start writing specs and scoping tasks, and only after that let agents work more freely.

---

## 8. Three generations of tools

AI coding tools have come in three generations, and each new generation is added on top of the older ones instead of replacing them.

![Three stacked generations of AI coding tools](images/tool-generations.png)

The **first generation** is autocomplete inside your editor. It helps you finish the line you are typing, but it is not really an agent. The **second generation** is chat-style agents that you supervise in real time while they work on your code. The **third generation** is agents that run on their own, often in loops, and need to be coordinated rather than watched step by step.

Many developers use all three every day. They still use autocomplete while typing, use a chat agent when working through a problem themselves, and use autonomous loops for routine work like sorting pull requests. Choosing the right generation for each task matters more than choosing which AI model is underneath.

Most of the difference between tools now comes from the **harness**, which is everything built around the model. This includes the prompts, the tools the agent can use, the sandbox it runs in, automatic checks called hooks, connections to other services, rule files like AGENTS.md, reusable skills, memory, and logs. Two popular coding tools might use very similar models, but they feel different mostly because of their harnesses. (Part 3 of this series looks at the harness in detail.)

---

## 9. Who benefits and who is at risk

The same tool that makes an experienced engineer much stronger can stop a beginner from building basic skills. Experienced developers benefit the most from agents, because the more fundamentals you have, the more an agent can multiply them. A beginner can now ship features without really understanding the problem, and they might never practice debugging enough to get good at it. In the past, good judgment developed naturally through years of practice, and agents now do much of that practice for us. Because of this, beginners should ask themselves "Am I learning?" and not only "Am I shipping?"

Research on productivity gives a mixed picture. In early 2025, the research group METR ran a careful study with 16 experienced developers working on large, mature projects. Before the study, the developers expected AI to make them 24% faster. When their work was measured, they were actually 19% slower. Even after the study, they still believed AI had made them about 20% faster.

![Bar chart of expected, measured, and believed speed changes](images/productivity-study.png)

A later and larger version of the study found a result close to zero, although the researchers warned that their group of developers was not fully representative. My reading of all this is that AI gives real gains, but they are smaller than the marketing suggests and bigger than the skeptics claim. The gains also depend on the task and on how disciplined the developer is. On a brand-new project with good specs, agents can make someone several times faster, while debugging old code may see almost no gain at all.

---

## 10. What a working day looks like

A realistic day with agents is less like science fiction and more like managing a busy team.

![A working day split into morning, middle of the day, and afternoon](images/working-day.png)

In the morning, the developer checks what the overnight loops produced. For example, a triage loop might have already sorted new issues and pull requests by urgency and closed the ones that break the rules, so the day starts with a sorted list instead of a messy one. Then they pick the real work for the day, write a short spec for each task, and send the tasks out to agents. A common pattern is five to ten agents across the day, with around five running at once. Simple jobs like documentation and test coverage can run loosely, while client work and anything sensitive runs under close supervision, with the developer reading every change.

A good rule is not to merge anything that you cannot defend against the spec. For tasks that need judgment, it helps to have one agent draft the work and a different agent check it, and then spot-check both yourself. Using models from two different companies, one to write and one to criticize, also helps, because the places where they disagree are often where the bugs are. Different review tools tend to catch different problems, so two average reviewers with different blind spots often do better than one good reviewer.

The work feels different from a few years ago. Instead of focusing on one problem in one editor window, developers now switch constantly between reviewing a change and helping an agent that is stuck. There are far more decisions to make compared to the amount of typing, and some days the tiredness comes from making too many decisions rather than from typing too much.

A few things tend to surprise people:

![Five cards describing common surprises](images/surprises.png)

1. **The work moves around but does not shrink.** There are more changes, more threads, and more decisions per hour. However many agents you run, you are still limited by your own attention.
2. **The tempting trap.** An agent produces something that looks right, and a tired person approves it because nothing seemed wrong. The best defense is structure rather than willpower: tests, automatic gates, second opinions, and several independent ways of catching a problem.
3. **Tools keep changing.** Developers often have to rewrite parts of their setup every month. The products change, but good patterns, rule files, and skills keep their value.
4. **Prepared teams win.** Agents strengthen whatever a codebase already has. Clean projects give the best results, and messy projects produce more mess.
5. **Agent-built code ages quickly.** A brand-new project where agents work well can start to feel like an old, hard-to-change project within a few months, once it becomes too big for an agent to understand all at once. The cost of skipping the outer loop does not show up in the first week.

---

## 11. Matching freedom to what you can check

The most important rule in this brief is simple: **give an agent as much freedom as you can check, and decide this separately for each task.**

![Four kinds of projects arranged by how much freedom agents get and how many people could be hurt](images/autonomy-tiers.png)

Here is how this can look in practice:

- **Migrating an old project that has not launched yet** can get the most freedom, because almost nobody can be hurt and the checks are cheap (for example, "does it build?" and "does it pass type checking?"). Even here, it is smart to build the checks first: make the project build, make it pass type checking, and write tests that record how the code currently behaves before letting the migration run.
- **A personal new project** can get high freedom, with automatic checks and occasional spot checks by a person.
- **A public open-source project** can use loops to sort incoming work, but a person should still own every merge.
- **A client's production app** should get short loops and no merges without a person, because someone must be able to explain what changed and why it was safe, possibly months later.

The amount of freedom should depend on who gets hurt if something goes wrong. It has nothing to do with how technically difficult the task is, and the number of agents you run is not what separates these levels.

As agents get more reliable, even careful reviewers may stop reading every single line of code. What should never go away is accountability. There must always be a person who can answer for the code in production and take responsibility when something goes wrong.

---

## Conclusion

Vibe coding means accepting an AI's changes without reading them, and it is a reasonable choice for low-stakes, throwaway work. The problems start when the same habits are used on software that real people depend on. Most developers move between five zones of care during a normal day, and the biggest danger is believing you are being more careful than you really are.

AI agents have made the inner loop of writing and running code fast and cheap, so the real work has moved to the outer loop of planning, reviewing, testing, and taking responsibility. Teams that remove review to go faster may find out about their problems too late, while teams that spend a little time on alignment up front can go faster without losing quality. The four habits of plan, direct, test, and own are what make this possible.

In the end, the key idea is to match the agent's freedom to what you can check and to who could get hurt. Agents can do more and more of the work, but a person still needs to stand behind what ships.

---

**Next:** [Part 2: Finding Where You Stand](../02-finding-where-you-stand/README.md) · [Back to all parts](../README.md)
