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

Follow the arrows and notice what is missing. Nobody plans the work, nobody reads the code, and nobody tests it on purpose. The only check is "does it run?" When it doesn't, the error message goes straight back to the AI, and the loop starts again.

Two details are easy to forget. Vibe coding means not reading the changes, and that habit has nothing to do with AI itself. And it was first named for throwaway projects, where a mistake costs almost nothing.

## What is a diff?

![What a diff looks like](images/what-is-a-diff.png)

A diff is the list of changes the AI made. Red lines were removed and green lines were added. Vibe coders don't read it.

In the picture, the AI changed two small functions. It looks harmless, but one green line now also passes a currency to the payment call. If nobody reads the diff, nobody knows that changed. Reading the diff is how you know what the AI actually did, and not just what you asked it to do.

## Why it can go wrong

![Day 1 it works, day 8 it breaks](images/a-week-later.png)

It might work on day one. A week later something breaks, and nobody understands the code. The person never read it, and the AI doesn't remember writing it.

That second point surprises people. Each new chat with an AI starts fresh, so it has no memory of last week's work. When the person didn't read the code either, nobody on the team has ever looked at it. Fixing a bug then means reading all of it for the first time, under pressure.

---

## It depends on the stakes

![Low stakes and high stakes projects](images/same-tool-different-stakes.png)

On a side project with no users, a mistake is cheap, so vibe coding is fine. On an app that handles money, every change needs to be read.

The two boxes use the same AI tool. The only difference is who gets hurt when something breaks. On the left, nobody uses the project yet, so you can undo a mistake and move on. Accepting a hundred changes without reading each one can be the sensible choice there. On the right, real customers pay through the app. A quiet bug there can charge someone twice, so nothing merges until a person has read it.

![Habits can follow you](images/habit-slip.png)

The danger is carrying the same habit from one to the other. The fix is to put safety rules into the project settings, so you don't have to rely on memory.

Look at the two quotes. They are the same sentence, said by the same person a few hours apart. In the morning it is a good shortcut. In the afternoon it is a risk, and it doesn't feel any different when you say it. That is why the safety rule should live in the project itself, for example a required review or a check that must pass before anything merges. Then the project stops you, even on a day when you forget which mode you are in.

---

## One name, two very different things

![Careless and careful ways of working](images/two-workflows.png)

People started calling careful AI work "vibe coding" too. That caused a lot of confusion.

Both boxes use the same AI agent, but that is all they share. On the left, there is no plan, no review, no tests, and no owner. On the right, there is a written plan, every change is reviewed, tests must pass, and one person is responsible. From a distance both look like "someone using AI to write code." Calling them by the same name made people judge careful work as if it were careless, and careless work as if it were safe.

![Better names for the careful way](images/better-names.png)

So people suggested new names. The test is simple: do you still care about the code?

Simon Willison suggested "vibe engineering." Kent Beck suggested "augmented coding." Later came "agentic engineering," which this series uses. The names differ, but they all draw the same line, shown in the two boxes. If you stopped caring what the code looks like, that is vibe coding. If you still own its quality while the AI does the typing, that is careful AI coding.

![Skills that matter more now](images/skills-shift.png)

Typing code fast is worth less now. Judgment and checking work are worth a lot more.

The short grey bar is the skill the AI took over: turning an idea into lines of code quickly. The long green bar is everything around it. That means deciding what to build, choosing a design, and spotting what is wrong in code that looks right. Kent Beck put it this way after trying ChatGPT in 2023: most of his skills lost their value, but the few that were left became far more powerful.

---

## The five zones

![Five zones of working with AI](images/five-zones.png)

Most of us move between these zones every day. That's normal. Just pick the right zone for the task.

Read the zones from left to right, each one more careful than the last. In zone 1 you accept everything. In zone 2 you skim and fix what looks clearly wrong. In zone 3 you have a rough idea and some tests, which is fine for tools only your team uses. In zone 4 you write the plan first, check the real changes, require tests to pass, and put one person in charge. Zone 5 adds many agents, with some of them checking the others. The bottom row of each card tells you where that zone fits. Moving between zones is not a mistake. Using the wrong zone for the job is.

![Zone 3 can look like zone 4](images/zone3-looks-like-zone4.png)

The biggest danger is thinking you're in zone 4 when you're really in zone 3. Everything seems fine, but there's no real plan and too few tests.

The two code windows at the top are identical, and both have a green tick. That is what you see. The blue area underneath is what is really there. On the left, nobody wrote down what search should do, the tests don't cover much, and nobody owns it. On the right, all three exist. You can't tell them apart by looking at the code. You find out when production breaks and nobody can say what shipped or why.

---

## The inner loop and the outer loop

![Inner loop and outer loop](images/inner-outer-loop.png)

The inner loop is writing and running code. Agents made it fast. The outer loop is everything around it: deciding, reviewing, shipping, and fixing. Most of the work is there now.

The small blue circle is the inner loop: write, run, adjust. The big orange circle is the outer loop: choose the work, check it, join it and ship it, watch it run, and help users. The two bars on the right show what changed. Before AI agents, most of a developer's time went into the inner loop. Agents shrank that part, so now most of the time goes into the outer loop. That is why this series spends so much time on planning, reviewing, and testing. That is where the time goes now.

![A triage loop](images/triage-loop.png)

Agents can help with the outer loop too. For example, a loop can sort a busy project's pull requests every day. It never merges anything, though. A person does that.

Start on the left. A popular open-source project can get dozens of new issues and pull requests every day. An agent runs on a schedule, for example every morning, and does three jobs. It sorts and summarizes each item by how urgent it is. It closes items that break a clear written rule, such as "every pull request must come with a test." And when you change code, it lists the open issues your change affects. All three paths end at a person. The loop sorts your attention, so you start the day with a short, ordered list. Deciding what gets merged stays with you.

---

## How far can automation go?

![Six levels of automation](images/automation-levels.png)

Some people rate AI coding in levels, the way self-driving cars are rated. At the top level, the "lights-off factory," people never see the code at all.

Read the steps from left to right. At level 0 the AI only suggests the next few words. At level 2 it writes bigger parts and you check each one. At level 3 it does whole tasks and you review each pull request. At level 4 a team of agents does the work while you write specs and review results. At level 5 nobody reads the code at all. Each step up hands more of the checking to the machine, not just more of the typing.

![Where developers really are](images/where-people-are.png)

Most people are around level 2, even if they think they're higher.

The ten figures stand for ten people who call themselves AI-native developers. Nine of them work around level 2, where the AI writes bigger pieces and they check each one. Only one works higher. The top of the ladder gets talked about much more than it gets used.

![Teams that tried the top level](images/top-of-ladder.png)

A few teams have tried level 5. They were top engineers working on their own projects.

At a large company, agents wrote about a million lines of code that went in with no human review. A small company with three engineers went further and made it a rule that humans must not write or review code. Each engineer used about $1,000 of AI a day. These are real experiments, and they are worth knowing about. But they were run by very strong engineers on their own products, so the results don't carry over to a typical team.

![More code, lower quality](images/more-code-lower-quality.png)

Across many teams, more AI has meant more code but lower quality. AI is trained to pass tests. Nothing in its training rewards code that is easy to change later.

The horizontal axis is how much a team uses AI. As use goes up, the blue line, the amount of code, keeps rising. The red line, quality, slowly falls, and the gap gets wider the more AI a team uses. The box on the right explains why. A test can tell whether the code works today. It can't tell whether the code will still be easy to understand and change next month, so the AI is never rewarded for that. More pull requests aren't the problem. More bad pull requests are.

![Two ways to run a software factory](images/two-factories.png)

A better way is to plan for about an hour first. Then agents can build much faster and the quality stays high.

Compare the two rows step by step. The top row goes straight from a request to agents writing code, then merges with no review, so problems turn up late, often found by users. Removing the review also removed the thing that would have warned you. The bottom row adds about an hour of agreeing on the goal and writing a spec. That hour removes most of the guesswork, so the agents build two to three times faster. Tests, checks, and a human review then catch what is left. The agents are the same in both rows. The difference is the outer loop around them.

---

## A better name: agentic engineering

![Agentic engineering](images/agentic-engineering-name.png)

In 2026, Karpathy suggested "agentic engineering." You direct agents, and doing it well takes real skill.

The two halves of the name each say something. "Agentic" means you mostly don't type the code yourself any more. You direct agents and watch over their work. "Engineering" means this is a real skill that can be learned and done well or badly. A casual name invites casual work, while a serious name gets planned and reviewed. The box at the bottom says what the name should promise: there was a written plan, someone checked the changes, and real tests back up the work.

---

## Four habits

![Four habits that hold up good work](images/four-habits.png)

Plan, guide, test, and take ownership. If one is missing, the others start to slip. If you're starting from scratch, set up tests first.

Think of the picture as a building. The roof is working code you can trust, and it rests on four columns.

- **Plan:** write a short spec before you prompt. A good rule is not to start until you can describe the task in one paragraph.
- **Guide:** give the agent a clear, small task. Then read its changes the way you would read a teammate's pull request.
- **Test:** write or review the tests yourself, so the agent can't simply change a test to make it pass.
- **Own it:** one person answers for what ships.

Remove any column and the roof starts to lean. The list on the right gives the build order when you start from nothing. Tests and automatic checks come first, then ownership, then specs and scoped tasks. Only then do the agents get more freedom.

![Writer agent and checker agent](images/maker-and-checker.png)

One agent writes and a different one checks. The writer should never grade its own work.

The blue writer agent finishes the work. A separate orange checker agent then reviews it with fresh eyes. In this example, the writer said the page was fast enough. The checker noticed that the speed had only been measured on a desktop computer, while most users are on phones. The work was right about one thing and still wrong overall. A second agent with a different job is much more likely to notice that than the agent that did the work.

---

## Three kinds of tools

![Three generations of tools](images/tool-generations.png)

There's autocomplete, chat agents, and agents that run on their own. New kinds don't replace old ones. Each one is good for different jobs.

The picture is a stack, with the oldest tools at the bottom. Generation 1 is autocomplete inside your editor, which helps finish the line you are typing. Generation 2 is a chat agent you watch in real time while you work through a problem together. Generation 3 is agents that run on their own, often in loops or many at once, and these need organizing more than watching. A normal day uses all three. Matching the kind of tool to the task matters more than which AI model sits underneath.

![The model and the harness](images/model-plus-harness.png)

Most of the difference between tools comes from the "harness," which is everything built around the AI model. [Part 3](../03-inside-an-ai-agent/README.md) explains this.

The dark circle in the middle is the model, the engine. On its own, as the list on the right shows, it can only send back text. It can't open files or run tests, it forgets everything between calls, and it may say a task is done when it isn't. The parts in the dashed ring fix those gaps: tools and actions, memory and context, permissions and a sandbox, tests and gates, recovery when something fails, and orchestration of several agents. Many popular coding tools use similar models underneath. What makes them feel different is mostly this ring.

---

## Who wins and who is at risk

![Experienced developers and beginners](images/seniors-and-beginners.png)

Agents make experienced developers much stronger. Beginners might skip the practice they need, so keep asking yourself if you're learning.

On the left, the sign is a multiplication. An agent multiplies what a developer already knows, so someone with strong basics gets much stronger. On the right, there is no sign. A beginner can now ship features without understanding the problem. Good judgment used to grow from years of writing and debugging code by hand, and the agent now does much of that practice. That is why the box at the bottom asks two questions. "Am I shipping?" is easy to answer yes. "Am I learning?" is the one to keep checking.

![What developers expected and what was measured](images/productivity-study.png)

In a 2025 study by METR, 16 skilled developers guessed AI would speed them up by 24%. In fact they worked 19% slower. Afterwards they still thought they'd been 20% faster.

The middle line in the chart sits at no change. The top bar is what the developers expected before the study. The red bar is what was measured while they worked on large, mature projects they knew well. The bottom bar is what they believed afterwards, even after being slower. The lesson is not that AI makes people slower. It is that our feeling of being faster is not a good measure. A follow-up study in 2026, with 57 developers and more than 800 tasks, found a result close to no change either way.

![The speed-up depends on the task](images/gains-by-task.png)

The speed-up is real, but it depends on the task. New projects with good specs gain the most.

The two bars show the two ends. A new project with a clear spec can go several times faster, because the agent knows exactly what to build and there is no old code to work around. Fixing bugs in old, unfamiliar code often ends up about the same speed as doing it yourself. Most real work sits somewhere between the two. So the honest answer to "how much faster will AI make me?" is: it depends on the task, and on how well you plan it.

---

## A normal day with agents

![A day of work with agents](images/working-day.png)

In the morning you write short specs and send tasks to agents. Then you spend most of the day reviewing. You type less, but you make many more decisions.

Read the three boxes as one day. In the morning, you look at what the overnight loops sorted, pick the real work, and write a short spec for each task. In the middle of the day, you send tasks out, maybe 5 to 10 in a day with about 5 running at once. Easy chores like documentation run loosely, and sensitive work gets watched closely. In the afternoon, one agent drafts and another checks, a second model reviews, and you merge only what you can defend against the spec. The two bars at the bottom sum it up. Far fewer keystrokes, far more decisions. Some days the tiring part is not your hands, it's how many decisions you made.

![Get a second opinion](images/second-opinion.png)

A good trick is to have one company's model write the code and another company's model review it. Where they disagree, there is often a bug.

Models from the same company often share the same blind spots, so they tend to miss the same mistakes. A model from a different company was trained differently and notices different things. The red circle in the middle is where their opinions clash, and that is the best place to look first. Two reviewers with different blind spots often catch more than one excellent reviewer.

![Five things that surprise people](images/surprises.png)

A few things surprise people. You still have plenty of work, but it's a different kind of work. Clean projects get better results. Code built by agents can get messy within months.

Each card is a lesson people learn once they run several agents.

- **The work moves around:** it doesn't shrink. Your own attention is still the limit.
- **The tempting trap:** work that looks right gets approved by a tired person, because nothing looked alarming. Tests and a second check protect you better than trying harder.
- **Tools keep changing:** products change every month, but good habits and your project's rule files keep their value.
- **Prepared teams win:** agents make a clean codebase better and a messy one messier.
- **Agent-built code ages fast:** within months a new project can grow too large for any agent to hold in mind. The cost of skipping the outer loop shows up then, not in the first week.

---

## The main rule

![Freedom should match what you can check](images/autonomy-tiers.png)

Give an agent as much freedom as you can check. A client's live app gets very little. An old project with no users can get a lot.

The vertical axis is how many people could get hurt if something goes wrong. The horizontal axis is how much freedom the agent gets. The four boxes form a staircase going down and to the right. A client's live app sits at the top left, with short loops and nothing merged without a person. A public open-source project lets loops sort the work, but a person owns every merge. A personal new project can get a lot of freedom, with automatic checks and spot checks. Migrating an old project that has no users yet gets the most freedom. Even there, you first set up cheap checks, such as "does it still build?", before letting agents run. Notice what the axes leave out. How hard the code is and how many agents you run are not what decides the level. Who could get hurt is.

![A person must answer for the code](images/someone-must-answer.png)

Agents can do more every year. A person still has to answer for the code.

After something breaks in production, a team holds an incident review and asks, "Who can explain this change?" Someone at that table has to answer what changed and why it seemed safe, sometimes months later. The agent can't sit in that meeting, can't be called at 3am, and has no reputation to lose. As agents get more reliable, people may read fewer lines of code. Being the person who answers for it does not go away.

---

## Try this

![Check your last five sessions](images/check-your-sessions.png)

Look back at the last five times agent code went into a real project. Answer these four questions for each one. Then ask if the stakes were low enough for the sessions where you were vibe coding.

Each column is one session and each row is one question. Did you write a plan first? Did you look at all the changes, well enough to explain them? Did tests exist before the change? Could you fix it in the middle of the night? A column of green ticks was careful work. A column with orange question marks was closer to vibe coding. For each of those, ask whether the stakes allowed it. A migration with no users is probably fine. A login flow is not.

---

## Summary

- Vibe coding is fine for throwaway work and risky for anything real.
- Agents made coding fast. Reviewing and checking are now most of the job.
- Plan, guide, test, and take ownership.
- Give agents only as much freedom as you can check.

---

**Next:** [Part 2: Finding Where You Stand](../02-finding-where-you-stand/README.md) · [All parts](../README.md)
