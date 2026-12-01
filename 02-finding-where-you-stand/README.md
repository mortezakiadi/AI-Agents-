# Finding Where You Stand

A simple map of how you work with AI agents, explained with pictures.

![Cover](images/cover.png)

*Part 2 of 5 · [All parts](../README.md)*

---

## The big idea

People often describe AI coding as a ladder you climb. A ladder mixes up two different skills, though. A map with two directions shows more clearly where you are and how much risk you're taking.

---

## Ladder vs. map

![A ladder and a map](images/ladder-vs-map.png)

Most of the steps on popular ladders are about one agent. Running many agents gets crammed into the last few.

Read the ladder on the left from the bottom up. The first five rungs all describe a single agent: first it asks permission, then it asks less, then it stops asking, and then you only watch where it is heading. A second agent doesn't appear until "3 to 5 agents by hand." Everything about running many agents is squeezed into the top three rungs. A ladder also suggests that every step up is better, and that is the part that misleads.

The map on the right gives each skill its own direction. Up is how much one agent does on its own. Right is how many agents you run. The two people on the map show why this matters. One trusts a single agent fully but has never run two. The other runs five agents and still reads every change. A ladder would rank one above the other, but they are good at different things.

![Two different skills](images/two-skills.png)

There are really two skills here. Autonomy is how far one agent gets on its own. Orchestration is how many agents run at once.

The left card is about time. How long can one agent keep working before it needs you? The right card is about headcount and organization. How many agents are working at once, and who decides who does what? You can grow either one without the other. The rest of this part keeps these two ideas apart.

![The autonomy slider](images/autonomy-slider.png)

Only give an agent more freedom once it has shown it can be trusted.

Andrej Karpathy described this as a slider in 2025. Think of a suit that makes a person stronger, rather than a robot that replaces them. At the left end, you do most of the work and the agent helps. At the right end, the agent does most of it. You don't jump to the right end on day one. You move the slider a little at a time, each time the agent has proven it is reliable on that kind of task.

![Good at one is not good at the other](images/two-engineers.png)

Being good at one skill doesn't make you good at the other.

Engineer A lets one agent run for a long time without checking in, but has never managed two at once. Engineer B runs five agents in parallel but still reads every change. Both are skilled. Engineer A is strong on autonomy. Engineer B is strong on orchestration. If you only had a ladder, you would have to call one of them "higher," and that would tell you nothing useful about either.

---

## The map and its five stages

![The two-axis map](images/two-axis-map.png)

Put the two skills on a map and you get five stages, from S1 to S5. You can move between them many times a day.

The five stages run along the diagonal, from bottom left to top right. S1 is working side by side with one agent. S2 hands off a task and watches. S3 hands off a task and leaves. S4 runs a few agents at once. S5 runs many. The note on the right is important: checking work goes along with every stage and is never skipped.

The map has two more useful places off the diagonal. In the top left is the "lone hacker," one trusted agent working alone on a hard bug, with no other agents running. In the bottom right are many agents, each watched closely, which works when the job splits into slices that each matter. Both are good places to work. The top right corner is different. That is the lights-off factory, and people reach it by removing the checks.

![The five stages in detail](images/five-stages.png)

Each stage is a different kind of work. A higher number doesn't mean better.

Read each column from top to bottom. The rows show what you do, what the agents do, your role, and the typical setup. At S1 you steer each move and approve every action, so you are the writer. At S2 you give one clear task and watch, so you become a helper and checker. At S3 you explain the task, leave, and check what comes back, so you are the planner and checker. At S4 you manage three to five agents yourself, like a team lead. At S5 you set the goals and only step in when something is off, so you are the supervisor. Each column needs different skills. None of them is the "best" column.

![Zones and stages](images/zones-vs-stages.png)

Zones from Part 1 measure how careful you are. Stages measure how the work is organized.

The two cards show that the two scales are separate. On the left, one agent at stage S2 is used with a careful zone 4 process, with a plan, real review, and tests. That is one agent, but done right. On the right, many agents at stage S4 are used with a careless zone 1 process. That produces a lot of output that nobody can review. A higher stage with a careless process is worse than a lower stage with a careful one.

---

## Goals and loops

![Goals and loops](images/goals-and-loops.png)

A goal keeps working until a clear finish line is reached. A loop runs again and again on a timer.

The left side is a goal. You give the agent a task with a finish line you can measure, for example "fix every failing test in one folder" or "get the home page under 2 seconds." After each try, a separate checker asks whether the finish line has been met. If not, the agent tries again. A turn limit stops it from trying forever.

The right side is a loop. It doesn't have a finish line. It runs on a schedule, for example checking logs, watching outside systems, or looking at the project every night. The line at the bottom shows how they fit together: each night, a loop finds new bug reports and starts a goal for one of them, and that goal ends when its tests pass.

![How to earn more autonomy](images/earn-autonomy.png)

To give an agent more freedom, you need two things: a clear point where it should stop, and a checker that's separate from the agent that wrote the work.

Each step toward more freedom is paid for the same way. The first card means you can say exactly when the job is done, in a way that can be checked. "Make it better" isn't a stopping point, but "page loads in under 2 seconds" is. The second card means the work is checked by a different agent or a test, never by the agent that wrote it. An agent that grades its own work tends to give itself a pass.

![A triage loop](images/triage-loop.png)

Here's an example. A loop sorts a busy project's incoming work every day, but a person still does the merging.

This is orchestration working well. On the left, dozens of new issues and pull requests arrive every day, which is too many to sort by hand. The agent runs on a schedule and sends each item down one of three paths. It summarizes items by urgency, closes items that break a clear written rule, and lists the open issues a code change affects. All three paths end at a person. The coordination is automated. The judgment of what gets merged stays human.

---

## Checking goes with every stage

![Verification goes with every stage](images/verification-constant.png)

The more freedom and agents you add, the more checking matters. If you remove the checks, problems still happen. You just find out late.

The five stages run from left to right, and the green band runs under all of them. That band is the checking: tests, separate checking agents, and human review. It never ends at a certain stage. If anything, it matters more as you move right. At S5, one missed bug can be copied by many agents across the whole project. Remove the green band and you get the lights-off factory. Problems still happen there, but nothing warns you, so you hear about them late, often from users.

![People keep the judgment](images/who-does-what.png)

In real use, people make most of the decisions and AI does most of the typing.

The top two bars come from a large study of real AI coding sessions. People made about 70% of the planning decisions. The AI did about 80% of the actual work. The bottom two bars show the "delegation gap." Developers use AI in about 60% of their work, but they fully hand over at most about 20% of tasks. In practice, more freedom means handing off the doing while keeping the deciding.

---

## Pick the stage for each task

![Pick the stage based on the stakes](images/stage-by-stakes.png)

Choose the stage based on what a mistake would cost, not on how hard the task sounds.

Compare the two cards. The payments ledger ticket says "simple," but it belongs at S1 or S2, because a quiet mistake there could cost a fortune. The chore ticket says "complex," but it can run at S4, because its failures show up fast and are cheap to undo. How hard a task sounds is a poor guide. Ask instead who gets hurt if it goes wrong and how fast you would notice. Always using the highest stage you have ever seen means you aren't really choosing.

![Build the checks first](images/checks-before-freedom.png)

Even on low-risk work, set up cheap checks before you let agents run wide.

The four steps run in order. First, make the project build. Second, make it pass type checks. Third, write tests that record how it works today, before anything changes. Only then, in step 4, let agents run wide. The note at the bottom explains why step 3 matters on old projects. "The tests pass" and "it still works the same" are two different claims. Tests that record today's behavior are what connect the two.

![Tools by stage](images/tools-by-stage.png)

Each stage uses a different setup.

At S1 and S2 you use a chat session where the agent asks permission for each action. At S3 the agent runs without a chat window, in its own copy of the code, and sends back a pull request when it is done. At S4 you run several of those at once, each in its own copy, and watch them from one place. At S5 the tools let agents hand tasks to one another, so you don't have to pass work between them yourself.

![Built by hand first, then built in](images/built-by-hand-first.png)

A lot of features started out as scripts people wrote by hand. Later the tools added them as built-in features.

Before coding tools had loops built in, people wrote their own as shell scripts. Later the tools added the same idea as a feature, with safety rails. The idea stayed the same, but it became much cheaper to use. That leads to two lessons. Don't spend weeks building something the tools will probably offer soon. And the people who built it by hand understand how it can fail, so they know when to trust the built-in version and when not to.

![How the four habits change](images/habits-on-the-map.png)

The less you watch, the more your written plan has to explain. Owning the result never changes.

These are the four habits from Part 1. **Plan** grows as you step back, because the written plan has to say what you would otherwise have said while watching. **Guide** goes along with planning, so the less you watch, the clearer each task has to be. **Test** turns into lasting tests and checking agents that run without you. **Own it** doesn't move at all. An agent can't be called at night or explain itself after an outage. Watch out for the phrase "the orchestrator handles that" when the orchestrator doesn't actually handle it.

---

## One task, five stages

![One task at each stage](images/rate-limit-example.png)

Here's one task, adding a password reset, done at each of the five stages. The higher the stage, the more the plan and the tests have to do.

Follow the same task down the rows. At S1, you talk through how the reset link should work, decide yourself, and read each edit. At S2, one agent gets the task while you watch it. At S3, you write a short spec: the link works once, expires after 30 minutes, and the email says who asked. The agent sends back a pull request, and tests check that an old link is refused. At S4, it is one of five login tasks running side by side, all passing the same tests. At S5, you set a goal weeks ago, "accounts are safe to recover," and the system spots this change by itself and asks you to approve it. The task is the same in every row. What changes is how much has to be written down and tested in advance.

---

## The very top

![The very top, and the fine print](images/frontier-fine-print.png)

Some experts run hundreds of agents. They still check everything, and they only do it on lower-risk projects.

The left side is the headline. One well-known engineer manages hundreds of agents on a normal morning and hasn't written code by hand for about eight months. The right side is the fine print that people often miss. He still uses heavy checks, including tests and reviewer agents. He can still read any change himself. He uses this way of working on newer, lower-risk projects, and he says critical systems are still unsolved. It is real, but it is the best possible engineer working on his own project. That doesn't make it a model for a team running a system that earns money.

![Predictions and reality](images/prediction-vs-reality.png)

AI coding really is growing. Big predictions about dates have often been wrong.

The top two bars compare a promise with a result. In early 2025, a prediction said AI would write 90% of code within months. A later estimate for that same company's own code was closer to 50%. The bottom two bars repeat the delegation gap. AI is used in about 60% of developers' work, but at most about 20% of tasks are fully handed over. The direction is real. The dates in the headlines are not reliable.

![The real limit is your attention](images/five-at-once.png)

The limit isn't the number of agents. It's how many you can keep track of while still standing behind every merge.

Many experienced developers find their limit is about five agents at once. That limit doesn't come from cost or from the tools. It comes from attention: how many threads you can follow while still being able to defend each change you merge. You raise that limit by making checking cheaper, so agents review each other and only failures reach you. Adding more agents doesn't raise it.

---

## How to find yourself on the map

![Find yourself on the map](images/locate-yourself.png)

Two questions tell you where you are. Three more tell you whether it's safe.

The left side places you on the map. Question 1, how long one agent works without your help, gives your height. Question 2, how many agents work at once and who organizes them, gives your position from left to right. The right side checks whether that position is safe. If it's wrong, when would you find out? Can you easily roll it back? What evidence shows it worked? If the honest answers are "late," "not easily," and "we just believe the agent," then nothing is really being checked. That setup looks exactly like a well-run one until it breaks.

![Three problems with planning](images/planning-problems.png)

Planning ahead helps, but it has traps.

The first card is about reading. A plan can sound clear and confident and still be wrong, and reading it isn't the same as checking it. The second card is about length. Once a prompt holds roughly 150 to 200 rules, the model starts skipping the ones in the middle. The third card is about space. Just getting to know the code can use about 40% of the agent's working memory before planning even starts. Each of these breaks a plan quietly, without an error message.

![Small phases you can check](images/small-phases.png)

So plan in small steps that you can check one at a time.

The steps go from the product idea, to the architecture, to the design, and finally to thin working slices. Each phase uses a small amount of the agent's memory and ends with something you can actually test. Then you check it before the next phase builds on top of it. A step isn't finished just because its summary sounds good. It is finished when its result has been checked.

![A nice dashboard is not stage 5](images/nice-dashboard.png)

Plenty of people who say they're at S5 are really at S4, just with a fancy screen.

The speech bubble says "We run at S5!" The note underneath tells the real story: the work is still coordinated by hand, so it is S4. The stage is not set by the number of agents or how good the screen looks. It is set by how much of the organizing you no longer do yourself.

![Five ways to misread the map](images/misreadings.png)

These are five common ways people misread the map.

- **Treating stages like ranks:** a higher stage is different work, and picking the right one is what deserves praise.
- **Copying the experts:** what top engineers do on their own projects shows what is possible. It doesn't tell you where you should stand.
- **Counting agents:** ten agents that you still coordinate by hand are stage 4, whatever the dashboard says.
- **Checks just for show:** having a check isn't enough. Ask to see the changes, the test results, and what is still missing, and don't accept the agent's summary in place of them.
- **Giving away too much access:** when you get tired of approving every action, don't just switch the prompts off. Use sandboxes, limited folders, allowed commands, and hooks instead.

Each one leads people to take on more risk than they think they are taking.

![Map your last three tasks](images/audit-yourself.png)

Try this with your last three tasks. Look out for important work you handed off without checks you trust.

For each task, write down three things: how much freedom you gave, how many agents worked and who coordinated them, and what was at stake. In the example, the docs update got high freedom with low stakes, which is fine. The new search page got medium freedom and three agents, with medium stakes. The payment fix got high freedom with high stakes, and that is the row to worry about. If you lead a team, compare maps with your teammates. Two people who both say they "run agents in parallel" can be at very different stages.

---

## Summary

- Autonomy and orchestration are two separate skills.
- The five stages are choices you make for each task, not ranks.
- Checking work goes with every stage. Never skip it.
- Choose the stage by what a mistake would cost.
- Your real limit is how much work you can honestly stand behind.

---

**Previous:** [Part 1: Vibe Coding and Agentic Engineering](../01-vibe-coding-and-agentic-engineering/README.md) · **Next:** [Part 3: Inside an AI Agent](../03-inside-an-ai-agent/README.md) · [All parts](../README.md)
