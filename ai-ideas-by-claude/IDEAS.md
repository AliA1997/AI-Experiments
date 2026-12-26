# Ideas Generative by Claude

## SkillBench: 24 ideas (December 26, 2026)

**About SkillBench:** a website and VS Code extension that grades AI skills and helps people fix them.

> **Please read first:** this run could not open the SkillBench code. The ideas are based on the notes in this repo's `prs-across-7-days` folder, which describe grading, report cards, comparisons, score history, automatic fixes, shared rubric links and the extension. Some ideas may already exist in part, so check the app before building one.

Words such as *skill*, *rubric* and *trigger* are explained in [legend.md](legend.md). How the ideas were found is in the [log](logs/2026-12-26-skillbench-ideas.md).

**The main finding:** at least ten tools already check a skill file for mistakes ([list](logs/2026-12-26-skillbench-ideas.md#similar-tools-found)). SkillBench can stand out by proving a skill *works*, by showing how a *group* of skills behaves together, and by welcoming people who do not code.

### Start with these five

| Order | Idea | Why first |
|---|---|---|
| 1 | Living Score Badge | Small job, and every use advertises SkillBench |
| 2 | Why Won't It Load? Doctor | Small job, and solves an urgent, searchable problem |
| 3 | Clash Map | Few rivals, and gets more useful with every skill added |
| 4 | Skill Duel | The strongest reason to trust SkillBench over a plain checker |
| 5 | Team Shelf | The clearest route to income; test demand before building |

**Effort** is a rough guess for one developer: *Small* is up to a week, *Medium* is one to three weeks, *Large* is a month or more. **Running cost** is also an estimate, not a quote.


---

## Prove a skill works

### 1. Skill Duel

Run the same task twice, once with the skill and once without, and show the two answers side by side with a winner.

- **Why more people would use it:** A grade says a skill is well written. A duel says it is worth installing, which is the question buyers and teammates ask.
- **What we found:** In one study, 16 of 84 tasks got worse when a skill was added. ([SkillsBench study](https://arxiv.org/html/2602.12670v1))
- **First version:** Three test tasks per skill, repeated a few times because results vary between runs. Users supply their own AI key.
- **Effort:** Medium · **Running cost:** Near zero; users pay their own AI usage

### 2. Fire Drill

Write ten sample requests for one skill: five that should wake it up and five that should not. Show which ones it gets right.

- **Why more people would use it:** "My skill never runs" is a common complaint, and this gives a clear pass or fail.
- **What we found:** One write-up reports a gap of almost 25 points in activation between vague and direct descriptions. ([DEV: 5 reasons a skill does not trigger](https://dev.to/dev_encyclopedia/claude-code-skill-not-triggering-here-are-the-5-actual-causes-laj) · [Qiita: three ways to evaluate a skill (Japanese)](https://qiita.com/licux/items/9c640601a1dde7c18d9f))
- **First version:** Start with simple word matching. Label it as a simulation, since it does not copy any AI tool's real choice.
- **Effort:** Medium · **Running cost:** $0

### 3. Skill Diet

Show what a skill costs each time it is used, then suggest sections to cut. Display a before and after weight.

- **Why more people would use it:** Saving money and time is an easy benefit to understand, and before/after numbers get shared.
- **What we found:** Very long, exhaustive skills scored 2.9 points worse than no skill, while detailed but focused ones gained 18.8. ([SkillsBench study](https://arxiv.org/html/2602.12670v1) · [Zenn: benchmarking a skill (Japanese)](https://zenn.dev/redamoon/articles/article45-claude-code-skill-creator-benchmark))
- **First version:** Count the text size, flag repeated or generic lines, and let the user accept each cut.
- **Effort:** Small · **Running cost:** $0

### 4. Bug to Rule

Paste a conversation where the AI went wrong. Get back one new rule to add to the skill, plus a test for it.

- **Why more people would use it:** People come back every time something goes wrong, not only when they write a new skill.
- **What we found:** A Russian tester's guide advises turning every missed check into a new rule. ([Habr: a tester's skill pack (Russian)](https://habr.com/ru/articles/1058134/))
- **First version:** One text box, one suggested rule. Warn users to remove private details first.
- **Effort:** Medium · **Running cost:** Low; use the user's own AI key


---

## Fix problems other checkers miss

### 5. Clash Map

Drop in a whole folder of skills and see a map of which ones compete for the same requests.

- **Why more people would use it:** Most checkers look at one skill at a time. Anyone with a dozen skills needs this.
- **What we found:** A Chinese developer found that a new skill can hijack an older one, and that ordinary single-file checks miss it. ([Juejin: trigger words that fight (Chinese)](https://juejin.cn/post/7720484966560186377))
- **First version:** Compare descriptions for shared words and draw a line between pairs that overlap.
- **Effort:** Medium · **Running cost:** $0

### 6. Why Won't It Load? Doctor

A short question-and-answer helper that finds why a skill is ignored and gives the exact fix.

- **Why more people would use it:** It catches people at the moment they are stuck and searching for help, which is free search traffic.
- **What we found:** Causes include a doubly nested folder, a stray colon, no restart, and a reported 15,000-character limit on all descriptions together. ([DEV: 5 reasons a skill does not trigger](https://dev.to/dev_encyclopedia/claude-code-skill-not-triggering-here-are-the-5-actual-causes-laj))
- **First version:** One public page, no sign-in, five checks. Add the same button to the VS Code extension.
- **Effort:** Small · **Running cost:** $0

### 7. Skill Passport

Stamp each skill with the AI tools it should work in, such as Claude Code, Cursor, Codex and Gemini, and say what to change for the rest.

- **Why more people would use it:** It brings in users of every AI tool, not just one.
- **What we found:** Tools look in different folders and support different settings; VS Code ignores a skill whose name differs from its folder. ([Yage: how each AI tool loads skills](https://yage.ai/share/agent-skills-harness-portability-en-20260720.html) · [DEV: works in Claude Code, fails in VS Code](https://dev.to/moonrunnerkc/your-skillmd-works-in-claude-code-but-silently-fails-in-vs-code-k9b))
- **First version:** A small table of rules per tool, with the date each rule was last checked.
- **Effort:** Medium · **Running cost:** $0

### 8. Best-Before Date

Give each saved report card an expiry date. Recheck it on a schedule for dead links, old versions and new AI models.

- **Why more people would use it:** It gives people a reason to return after the first grade.
- **What we found:** One company flags any skill untouched for 90 days. OWASP, a security non-profit, lists outdated skills as a top-ten risk. ([The New Stack: team skill libraries (sponsored post)](https://thenewstack.io/engineering-team-skills-library/) · [OWASP: update drift](https://owasp.github.io/www-project-agentic-skills-top-10/ast07.html))
- **First version:** A weekly check of links and dates, with one summary email.
- **Effort:** Small · **Running cost:** Low; free email allowance to start

### 9. Copy Tracker

Detect that a skill was copied from another, then show what the original has fixed since.

- **Why more people would use it:** Many people copy a skill and forget it. This tells them what they are missing.
- **What we found:** 53% of reused skills are never changed after being copied. ([Study of how skills are copied and maintained](https://www.alphaxiv.org/abs/2607.00911))
- **First version:** The user pastes the original's link. Compare the two files and list the differences.
- **Effort:** Medium · **Running cost:** $0

### 10. Ingredients Label

A food-style label in plain words: reads your files, runs programs, goes online, asks for passwords.

- **Why more people would use it:** People who cannot read code can still decide whether to trust a skill.
- **What we found:** 26.1% of the skills studied had at least one security weakness. Those with bundled programs were about twice as likely to. ([Security study of 31,132 skills](https://arxiv.org/html/2601.10338v1))
- **First version:** Detect and list behaviours. Never print "safe", only "found" or "not found".
- **Effort:** Medium · **Running cost:** $0


---

## Bring new people in

### 11. Living Score Badge

A small image for a project's front page that shows its current SkillBench grade and links to the report.

- **Why more people would use it:** Every badge is a free advert seen by people who already use skills.
- **What we found:** In a survey, 88% agreed that badges signal project quality. ([Carnegie Mellon: study of project badges](https://www.cs.cmu.edu/~ckaestne/pdf/srcicse18.pdf))
- **First version:** SkillBench draws the image itself. Fade the badge to grey when the file changes, so it cannot mislead.
- **Effort:** Small · **Running cost:** Near zero; images can be cached

### 12. Spot the Broken Skill

One puzzle a day: a short skill with one hidden flaw. Players find it, keep a streak and share a spoiler-free result.

- **Why more people would use it:** It is fun without needing a skill of your own, and it teaches your scoring rules.
- **What we found:** A teaching skill was the runaway hit in our Hacker News search, with 728 points. That suggests interest in learning, not proof a puzzle will work. ([Hacker News: "Socratic Tutor" skill](https://news.ycombinator.com/item?id=50438261))
- **First version:** Write 30 puzzles up front. One static page and no accounts.
- **Effort:** Small · **Running cost:** $0

### 13. Roast My Skill

An optional funny review of a skill, on a card made for sharing, with the serious fixes underneath.

- **Why more people would use it:** Humour gets shared where a normal report does not.
- **What we found:** No direct evidence found. This is a creative bet, so test it cheaply.
- **First version:** Pre-written jokes matched to each failed check. Roast only skills the user submits, never the author.
- **Effort:** Small · **Running cost:** $0

### 14. State of Skills Report

A monthly public report on what is going right and wrong across public skills.

- **Why more people would use it:** Original numbers earn links and mentions. That builds trust before you can afford marketing.
- **What we found:** A skill checker that led with results from 4,000+ popular skills did well against similar launches on Hacker News. ([Hacker News: a skill checker launch](https://news.ycombinator.com/item?id=50889337) · [Analysis of 4,784 public skills](https://pradeep.md/2026/02/03/ai-agent-skills-database.html))
- **First version:** Grade a fixed sample of 200 public skills. Publish totals only, without shaming anyone.
- **Effort:** Medium · **Running cost:** $0

### 15. Rescue Shelf

A list of popular but neglected skills with low grades. Volunteers adopt one, fix it and offer the fix to its owner.

- **Why more people would use it:** Each accepted fix puts SkillBench in front of a new project and gives volunteers something to show.
- **What we found:** In one analysis, 612 of 4,784 skills scored below 60. ([Analysis of 4,784 public skills](https://pradeep.md/2026/02/03/ai-agent-skills-database.html))
- **First version:** Choose ten skills by hand. People send the fixes, not a bot, so owners are not spammed.
- **Effort:** Small · **Running cost:** $0

### 16. Interview Mode

Ask six everyday questions, such as "What do you do every Monday?", then write the skill file and grade it.

- **Why more people would use it:** It opens SkillBench to teachers, shop owners and office staff.
- **What we found:** A guide for non-technical teams says the file format itself is the obstacle. Skills an AI writes alone did not help on average, so the user's own knowledge must lead. ([Skills for non-technical teams](https://systemprompt.io/guides/claude-skills-non-technical-teams) · [SkillsBench study](https://arxiv.org/html/2602.12670v1))
- **First version:** A form with templates for three jobs. The user approves every line.
- **Effort:** Medium · **Running cost:** Near zero

### 17. Speak My Language

Show grades and fixes in Arabic, Spanish, Chinese, Japanese and Russian, including right-to-left layout.

- **Why more people would use it:** Most rival tools we found are English-first, while people already write about skill quality in other languages.
- **What we found:** This run found active articles in Chinese, Japanese and Russian. ([Juejin: trigger words that fight (Chinese)](https://juejin.cn/post/7720484966560186377) · [Zenn: benchmarking a skill (Japanese)](https://zenn.dev/redamoon/articles/article45-claude-code-skill-creator-benchmark) · [Habr: a tester's skill pack (Russian)](https://habr.com/ru/articles/1058134/))
- **First version:** Begin with one language and only the results page. Ask a native speaker to check it.
- **Effort:** Medium · **Running cost:** $0 with volunteer reviewers


---

## Meet people where they work

### 18. Grade Change Comment

When someone proposes a change to a skill on GitHub, post one comment: "B to A-, trigger wording improved, one new warning."

- **Why more people would use it:** The whole team sees SkillBench without signing up.
- **What we found:** GitHub's standard machines are free for public projects. Similar checkers exist, so the before/after story is the difference. ([GitHub: what Actions cost](https://docs.github.com/en/billing/concepts/product-billing/github-actions))
- **First version:** Reuse the current grader. Update the same comment rather than adding more.
- **Effort:** Medium · **Running cost:** $0 for you; it runs on the user's GitHub

### 19. The Skill That Grades Skills

Package SkillBench as a skill, so people can type "grade this" inside their AI tool.

- **Why more people would use it:** It can be listed in the same marketplaces where your users already shop.
- **What we found:** One developer already ships a scoring skill. Yours could stand out by linking to saved history and comparisons. ([DEV: skill-insp](https://dev.to/conanttu/skill-insp-a-skill-that-scores-other-skills-3gga))
- **First version:** One skill folder that calls the existing scoring rules and offers a link to the full report.
- **Effort:** Small · **Running cost:** $0

### 20. Private Mode

Do the AI part of grading inside the user's own browser, so the file never leaves their computer.

- **Why more people would use it:** Companies with confidential skills can try it with no approval process.
- **What we found:** WebLLM runs AI models in the browser with no server and works in browser extensions. ([WebLLM project page](https://raw.githubusercontent.com/mlc-ai/web-llm/HEAD/README.md))
- **First version:** Offer it as an option. Say clearly that the download is large and small models give weaker advice.
- **Effort:** Large · **Running cost:** $0 to run


---

## Build a community and an income

### 21. Rubric Gallery

Let anyone publish, copy and adapt a set of grading rules, such as "for lawyers" or "for game studios".

- **Why more people would use it:** Each author brings their own audience, and specialists get grades that fit their field.
- **What we found:** Skills helped very unevenly by field: 51.9 points in healthcare, but 4.5 in software. ([SkillsBench study](https://arxiv.org/html/2602.12670v1))
- **First version:** Build on the existing link that opens a rubric. Add a public list and a copy button.
- **Effort:** Medium · **Running cost:** Near zero

### 22. Give One, Get One

Review another person's skill and earn a human review of yours.

- **Why more people would use it:** It adds a human opinion at no cost and gives every user a reason to invite another.
- **What we found:** No direct evidence found. The main risk is too few reviewers at the start, so begin with one small group.
- **First version:** Three fixed questions per review. Match people by hand for the first 20.
- **Effort:** Small · **Running cost:** $0

### 23. Classroom Code

A teacher shares a code, students submit skills, and the class sees common mistakes without names.

- **Why more people would use it:** One teacher brings in 30 users at once.
- **What we found:** The strong response to a teaching skill hints at demand. Talk to three teachers before building. ([Hacker News: "Socratic Tutor" skill](https://news.ycombinator.com/item?id=50438261))
- **First version:** One code, one list, one export. Adults only at first, to avoid handling children's data.
- **Effort:** Medium · **Running cost:** Near zero

### 24. Team Shelf

A shared list of a company's skills showing owner, grade, last check and near-duplicates.

- **Why more people would use it:** This is the most natural paid plan: individuals stay free and teams pay.
- **What we found:** About 28% of listed skills were duplicates in one analysis. Teams also report unmanaged "shadow skills". ([Analysis of 4,784 public skills](https://pradeep.md/2026/02/03/ai-agent-skills-database.html) · [The New Stack: team skill libraries (sponsored post)](https://thenewstack.io/engineering-team-skills-library/))
- **First version:** Offer it to five teams as a paid trial before building it fully.
- **Effort:** Large · **Running cost:** Low; aim to cover it with the first paying team
