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

![Two different skills](images/two-skills.png)

There are really two skills here. Autonomy is how far one agent gets on its own. Orchestration is how many agents run at once.

![The autonomy slider](images/autonomy-slider.png)

Only give an agent more freedom once it has shown it can be trusted.

![Good at one is not good at the other](images/two-engineers.png)

Being good at one skill doesn't make you good at the other.

---

## The map and its five stages

![The two-axis map](images/two-axis-map.png)

Put the two skills on a map and you get five stages, from S1 to S5. You can move between them many times a day.

![The five stages in detail](images/five-stages.png)

Each stage is a different kind of work. A higher number doesn't mean better.

![Zones and stages](images/zones-vs-stages.png)

Zones from Part 1 measure how careful you are. Stages measure how the work is organized.

---

## Goals and loops

![Goals and loops](images/goals-and-loops.png)

A goal keeps working until a clear finish line is reached. A loop runs again and again on a timer.

![How to earn more autonomy](images/earn-autonomy.png)

To give an agent more freedom, you need two things: a clear point where it should stop, and a checker that's separate from the agent that wrote the work.

![A triage loop](images/triage-loop.png)

Here's an example. A loop sorts a busy project's incoming work every day, but a person still does the merging.

---

## Checking goes with every stage

![Verification goes with every stage](images/verification-constant.png)

The more freedom and agents you add, the more checking matters. If you remove the checks, problems still happen. You just find out late.

![People keep the judgment](images/who-does-what.png)

In real use, people make most of the decisions and AI does most of the typing.

---

## Pick the stage for each task

![Pick the stage based on the stakes](images/stage-by-stakes.png)

Choose the stage based on what a mistake would cost, not on how hard the task sounds.

![Build the checks first](images/checks-before-freedom.png)

Even on low-risk work, set up cheap checks before you let agents run wide.

![Tools by stage](images/tools-by-stage.png)

Each stage uses a different setup.

![Built by hand first, then built in](images/built-by-hand-first.png)

A lot of features started out as scripts people wrote by hand. Later the tools added them as built-in features.

![How the four habits change](images/habits-on-the-map.png)

The less you watch, the more your written plan has to explain. Owning the result never changes.

---

## One task, five stages

![One task at each stage](images/rate-limit-example.png)

Here's one task, adding a password reset, done at each of the five stages. The higher the stage, the more the plan and the tests have to do.

---

## The very top

![The very top, and the fine print](images/frontier-fine-print.png)

Some experts run hundreds of agents. They still check everything, and they only do it on lower-risk projects.

![Predictions and reality](images/prediction-vs-reality.png)

AI coding really is growing. Big predictions about dates have often been wrong.

![The real limit is your attention](images/five-at-once.png)

The limit isn't the number of agents. It's how many you can keep track of while still standing behind every merge.

---

## How to find yourself on the map

![Find yourself on the map](images/locate-yourself.png)

Two questions tell you where you are. Three more tell you whether it's safe.

![Three problems with planning](images/planning-problems.png)

Planning ahead helps, but it has traps.

![Small phases you can check](images/small-phases.png)

So plan in small steps that you can check one at a time.

![A nice dashboard is not stage 5](images/nice-dashboard.png)

Plenty of people who say they're at S5 are really at S4, just with a fancy screen.

![Five ways to misread the map](images/misreadings.png)

These are five common ways people misread the map.

![Map your last three tasks](images/audit-yourself.png)

Try this with your last three tasks. Look out for important work you handed off without checks you trust.

---

## Summary

- Autonomy and orchestration are two separate skills.
- The five stages are choices you make for each task, not ranks.
- Checking work goes with every stage. Never skip it.
- Choose the stage by what a mistake would cost.
- Your real limit is how much work you can honestly stand behind.

---

**Previous:** [Part 1: Vibe Coding and Agentic Engineering](../01-vibe-coding-and-agentic-engineering/README.md) · **Next:** [Part 3: Inside an AI Agent](../03-inside-an-ai-agent/README.md) · [All parts](../README.md)
