# Ideas Generative by Claude

## SkillBench: 25 ideas (December 26, 2026, third version)

**About SkillBench:** a website and VS Code extension that grades AI skills. It also has a security lab, a code editor, coding assessments and a Claude connection.

This version was checked against the SkillBench guide, rubric, roadmap, extension notes and its two open pull requests (#27 and #28). Each idea says what the app does **today**, so the new part is clear. The code itself was not read line by line.

Words such as *skill*, *rubric* and *trigger* are explained in [legend.md](legend.md). How the ideas were found is in the [log](logs/2026-12-26-skillbench-ideas.md).

**The main finding:** many tools check a skill file for mistakes. SkillBench's security lab does something rarer: it tests whether a skill *helps*. Trust is also a growing worry, with thousands of fake skills reported this month. Build on that, and make results easy to share.

### Start with these

| Idea | Reach | Ease | Proof | Total |
|---|---|---|---|---|
| 7. Skill Passport | 3 | 2 | 3 | 8 |
| 11. Real or Fake Check | 3 | 2 | 3 | 8 |
| 12. Public Report Link and Badge | 3 | 2 | 3 | 8 |
| 17. Speak My Language | 3 | 2 | 3 | 8 |
| 2. Cheaper Model Finder | 3 | 3 | 2 | 8 |
| 6. Why Won't It Load? Page | 3 | 3 | 2 | 8 |

**How scores work:** each idea gets 1 to 3 for *reach* (how many new people it could bring), *ease* (3 is small, 1 is large) and *proof* (how strong the evidence is). Ties go to stronger proof, then wider reach, then list order. The scores are judgements, but the same rule was used for every idea.

**Effort** is a guess for one developer: *Small* is up to a week, *Medium* is one to three weeks, *Large* is a month or more. Running costs are estimates too.


---

## Prove a skill works

### 1. Skill Lab for Any Job

Let people test a skill on their own kind of task, with and without the skill, and see which result is better.

- **Today:** The security lab does this for three small Python apps, judging security only.
- **Why more people would use it:** A grade says a skill is well written. This shows it is worth installing.
- **What we found:** In one study, 16 of 84 tasks got worse when a skill was added. In another, 39 of 49 public skills made no difference to coding results. ([SkillsBench study](https://arxiv.org/html/2602.12670v1) · [Shvedkov: checking a skill (Russian)](https://shvedkov.pro/post/neyroseti/stati/navyk-ii-agenta))
- **First version:** Add one non-security task, such as cleaning up a spreadsheet file, using the same page and report.
- **Effort:** Medium · **Running cost:** $0; users run their own AI · **Score:** 7/9

### 2. Cheaper Model Finder

Show whether a skill lets a small, cheap AI model do a job that normally needs an expensive one.

- **Today:** The security lab already has the parts, but does not present results as savings.
- **Why more people would use it:** "This skill cuts your AI bill" is a message managers and solo builders both understand.
- **What we found:** In one study, a small model with skills passed 27.7% of tasks, while a larger one without skills passed 22.0%. The evidence is mixed: a separate coding study of a small model found a gain of only 1.2 points. ([SkillsBench study](https://arxiv.org/html/2602.12670v1) · [Shvedkov: checking a skill (Russian)](https://shvedkov.pro/post/neyroseti/stati/navyk-ii-agenta))
- **First version:** Run one lab app with a small and a large model, with and without a skill, then publish one honest before-and-after page.
- **Effort:** Small · **Running cost:** Low; a few AI runs · **Score:** 8/9

### 3. Fire Drill

Write ten sample requests for a skill: five that should wake it up and five that should not. Show which it gets right.

- **Today:** The rubric checks how the description is worded, not how it behaves.
- **Why more people would use it:** "My skill never runs" is a common complaint, and this gives a clear answer.
- **What we found:** One write-up reports a gap of almost 25 points between vague and direct descriptions. OpenAI and NVIDIA both publish skill testing guides or tools. ([DEV: 5 reasons a skill does not trigger](https://dev.to/dev_encyclopedia/claude-code-skill-not-triggering-here-are-the-5-actual-causes-laj) · [OpenAI: testing skills](https://developers.openai.com/blog/eval-skills) · [NVIDIA: SkillEvaluator](https://developer.nvidia.com/blog/evaluating-ai-agent-skill-performance-with-nvidia-skillevaluator/))
- **First version:** Start with simple word matching, labelled as a simulation.
- **Effort:** Medium · **Running cost:** $0 · **Score:** 6/9

### 4. Bug to Rule

Paste a conversation where the AI went wrong. Get one new rule for the skill and one test for it.

- **Today:** Self improvement starts from a typed goal, not from a real failure.
- **Why more people would use it:** People return each time something goes wrong, not only when writing a new skill.
- **What we found:** A Russian tester's guide advises turning every missed check into a rule. ([Habr: a tester's skill pack (Russian)](https://habr.com/ru/articles/1058134/) · [SkillBench guide](https://github.com/AliA1997/skillbench/blob/main/docs/GUIDE.md))
- **First version:** Add a "Start from a failure" button to Self improvement. Warn users to remove private details.
- **Effort:** Small · **Running cost:** Low; uses existing AI credits, so set a daily limit · **Score:** 7/9


---

## Fix real-world problems

### 5. Clash Map

Drop in a folder of skills and see a map of which ones compete for the same requests.

- **Today:** The rubric already compares a skill with its neighbours. There is no picture of the whole set.
- **Why more people would use it:** It turns a hidden check into something people want to screenshot.
- **What we found:** A Chinese developer found that a new skill can take over an older one's requests. Rival tools exist, so the visual map is the difference. ([Juejin: trigger words that fight (Chinese)](https://juejin.cn/post/7720484966560186377) · [Skill Doctor, a rival tool](https://skill-signal.org/tools/doctor))
- **First version:** Draw lines between skills using the overlap score the app already works out.
- **Effort:** Small · **Running cost:** $0 · **Score:** 7/9

### 6. Why Won't It Load? Page

A public question-and-answer page that finds why a skill is ignored and gives the exact fix.

- **Today:** The app checks the file, but not where it was installed or whether the AI tool was restarted.
- **Why more people would use it:** It catches people while they are stuck and searching for help.
- **What we found:** Causes include a doubly nested folder, a stray colon and no restart. A rival already offers a "Skill Doctor", so use a different name. ([DEV: 5 reasons a skill does not trigger](https://dev.to/dev_encyclopedia/claude-code-skill-not-triggering-here-are-the-5-actual-causes-laj) · [Skill Doctor, a rival tool](https://skill-signal.org/tools/doctor))
- **First version:** One page, no sign-in, five questions, ending in "grade my skill".
- **Effort:** Small · **Running cost:** $0 · **Score:** 8/9

### 7. Skill Passport

Stamp each skill with the AI tools it should work in, and say what to change for the others.

- **Today:** Grading is written for Claude Code skills.
- **Why more people would use it:** It welcomes users of Cursor, Codex, Gemini and other tools.
- **What we found:** Tools look in different folders and support different settings. ([Yage: how each AI tool loads skills](https://yage.ai/share/agent-skills-harness-portability-en-20260720.html) · [DEV: works in Claude Code, fails in VS Code](https://dev.to/moonrunnerkc/your-skillmd-works-in-claude-code-but-silently-fails-in-vs-code-k9b))
- **First version:** A small table of rules per tool, with the date each was last checked.
- **Effort:** Medium · **Running cost:** $0 · **Score:** 8/9

### 8. Best-Before Date

Give saved report cards an expiry date and recheck them for dead links and old versions.

- **Today:** Saved cards are fixed snapshots and never change.
- **Why more people would use it:** It gives people a reason to come back after the first grade.
- **What we found:** One company flags skills untouched for 90 days. OWASP lists outdated skills as a top-ten risk. ([The New Stack: team skill libraries (sponsored post)](https://thenewstack.io/engineering-team-skills-library/) · [OWASP: update drift](https://owasp.github.io/www-project-agentic-skills-top-10/ast07.html))
- **First version:** Show "graded 90 days ago, grade again" on old cards before building any emails.
- **Effort:** Small · **Running cost:** $0 to start · **Score:** 7/9

### 9. Copy Tracker

Detect that a skill was copied from another, then show what the original has changed since.

- **Today:** Not available.
- **Why more people would use it:** Many people copy a skill and forget it. This tells them what they are missing.
- **What we found:** 53% of reused skills are never changed after being copied. ([Study of how skills are copied and maintained](https://www.alphaxiv.org/abs/2607.00911))
- **First version:** The user pastes the original's link, and the app lists the differences.
- **Effort:** Medium · **Running cost:** $0 · **Score:** 6/9

### 10. Ingredients Label

A food-style label in plain words: reads your files, runs programs, goes online.

- **Today:** The Security tab covers this in expert language.
- **Why more people would use it:** People who cannot read code can still decide whether to trust a skill.
- **What we found:** 26.1% of the skills studied had at least one security weakness. ([Security study of 31,132 skills](https://arxiv.org/html/2601.10338v1) · [SkillBench guide](https://github.com/AliA1997/skillbench/blob/main/docs/GUIDE.md))
- **First version:** Rewrite the existing security results as a one-screen label. Never print "safe".
- **Effort:** Small · **Running cost:** $0 · **Score:** 8/9

### 11. Real or Fake Check

Paste a link to a skill and see warning signs before installing: a copied name, a brand-new owner, or a hidden download.

- **Today:** SkillBench reads the text of a skill. It does not look at who published it or whether it is a copy.
- **Why more people would use it:** Everyone who installs skills needs this, not only people who write them.
- **What we found:** In December 2026, researchers reported about 10,000 fake skills on one popular site. One fake showed 216,379 installs, so popularity is not proof of safety. ([Tproger: fake skills top a ranking (Russian)](https://tproger.ru/news/vredonosnye-skilly-dlya-ii-agentov-zanyali-verh-rejtinga-skills-sh))
- **First version:** Check the owner's account age, look-alike names and download commands. Say "warning signs found" or "none found", never "safe".
- **Effort:** Medium · **Running cost:** $0; uses public GitHub information · **Score:** 8/9


---

## Bring new people in

### 12. Public Report Link and Badge

Let owners make one report card public, and give them a small grade image for their project page.

- **Today:** Report cards are private. They can be downloaded, but not shared by link.
- **Why more people would use it:** Every shared report is a free advert.
- **What we found:** In a survey, 88% agreed that badges signal project quality. ([Carnegie Mellon: study of project badges](https://www.cs.cmu.edu/~ckaestne/pdf/srcicse18.pdf) · [SkillBench guide](https://github.com/AliA1997/skillbench/blob/main/docs/GUIDE.md))
- **First version:** An off-by-default "Make public" switch. Turn the badge grey when the skill changes.
- **Effort:** Medium · **Running cost:** Near zero · **Score:** 8/9

### 13. Spot the Broken Skill

One puzzle a day: find the hidden flaw in a short skill, keep a streak and share a spoiler-free result.

- **Today:** Not available, but the 60 rubric rules are ready-made puzzle material.
- **Why more people would use it:** It is fun without needing a skill of your own.
- **What we found:** A teaching skill was the biggest hit in our Hacker News search. That hints at interest in learning, not proof a puzzle will work. ([Hacker News: "Socratic Tutor" skill](https://news.ycombinator.com/item?id=50438261) · [SkillBench rubric](https://github.com/AliA1997/skillbench/blob/main/docs/skill-quality-rubric.md))
- **First version:** Write 30 puzzles, one for each of 30 rules. No accounts.
- **Effort:** Small · **Running cost:** $0 · **Score:** 6/9

### 14. State of Skills Report

A monthly report on what goes right and wrong across public skills.

- **Today:** The app has a blog, and the audits have already graded dozens of real skills for testing.
- **Why more people would use it:** Original numbers earn links and trust.
- **What we found:** A checker that led with results from 4,000+ skills did well against similar Hacker News launches. ([Hacker News: a skill checker launch](https://news.ycombinator.com/item?id=50889337) · [Analysis of 4,784 public skills](https://pradeep.md/2026/02/03/ai-agent-skills-database.html))
- **First version:** Grade a fixed sample of 200 public skills. Publish totals only.
- **Effort:** Medium · **Running cost:** $0 · **Score:** 7/9

### 15. Rescue Shelf

A list of popular but neglected skills. Volunteers fix one and offer the fix to its owner.

- **Today:** Not available.
- **Why more people would use it:** Each accepted fix introduces SkillBench to a new project.
- **What we found:** In one analysis, 612 of 4,784 skills scored below 60. ([Analysis of 4,784 public skills](https://pradeep.md/2026/02/03/ai-agent-skills-database.html))
- **First version:** Choose ten skills by hand. People send the fixes, not a bot.
- **Effort:** Small · **Running cost:** $0 · **Score:** 7/9

### 16. Interview Mode

Ask six everyday questions, then write the skill and grade it.

- **Today:** "Draft from description" makes a starter from a name and description, without AI.
- **Why more people would use it:** It opens SkillBench to teachers, shop owners and office staff.
- **What we found:** A guide for non-technical teams says the file format itself is an obstacle. ([Skills for non-technical teams](https://systemprompt.io/guides/claude-skills-non-technical-teams) · [SkillBench guide](https://github.com/AliA1997/skillbench/blob/main/docs/GUIDE.md))
- **First version:** Put a friendly question form in front of the existing draft feature, with three job templates.
- **Effort:** Small · **Running cost:** $0 · **Score:** 8/9

### 17. Speak My Language

Show grades and fixes in Arabic, Spanish, Chinese, Japanese and Russian, including right-to-left layout.

- **Today:** The guide and rubric are in English.
- **Why more people would use it:** Large groups of skill users work in other languages.
- **What we found:** Tencent's SkillHub reports over 100,000 skills and 10 million downloads a month, and scores skills with its own five-part system called TRACE. Active articles also exist in Japanese and Russian. ([Pandaily: Tencent SkillHub](https://pandaily.com/tencent-skillhub-trace-evaluation-100k-skills-20-percent-good-aug2026) · [Tencent Cloud: how TRACE scores skills (Chinese)](https://cloud.tencent.com/developer/article/2697930) · [Zenn: benchmarking a skill (Japanese)](https://zenn.dev/redamoon/articles/article45-claude-code-skill-creator-benchmark) · [Habr: a tester's skill pack (Russian)](https://habr.com/ru/articles/1058134/))
- **First version:** One language, results page only, checked by a native speaker. For Chinese, show how each SkillBench section matches a TRACE part.
- **Effort:** Medium · **Running cost:** $0 with volunteers · **Score:** 8/9


---

## Meet people where they work

### 18. Grade Inside Claude

Let people type "grade this skill" in Claude and get the result there.

- **Today:** The Claude connection can only list and read saved report cards.
- **Why more people would use it:** People get value without leaving the tool they already use.
- **What we found:** Another developer already ships a scoring skill. SkillBench could add saved history. ([SkillBench guide](https://github.com/AliA1997/skillbench/blob/main/docs/GUIDE.md) · [DEV: skill-insp](https://dev.to/conanttu/skill-insp-a-skill-that-scores-other-skills-3gga))
- **First version:** Add one read-only grading action that uses the existing automatic grader.
- **Effort:** Small · **Running cost:** Near zero; no AI call needed · **Score:** 8/9

### 19. Grade Change Comment

When someone changes a skill on GitHub, post one comment: "C to B, trigger wording improved".

- **Today:** The extension grades on the user's computer. Nothing runs on GitHub for other people's projects.
- **Why more people would use it:** A whole team sees SkillBench without signing up.
- **What we found:** GitHub's standard machines are free for public projects. Rival checkers exist, so the before-and-after story matters. ([GitHub: what Actions cost](https://docs.github.com/en/billing/concepts/product-billing/github-actions) · [SkillBench extension](https://github.com/AliA1997/skillbench/blob/main/vscode-extension/README.md))
- **First version:** Reuse the offline grader, and update one comment rather than adding more.
- **Effort:** Medium · **Running cost:** $0; runs on the user's GitHub · **Score:** 7/9


---

## Build a community and an income

### 20. Rubric Gallery

Let anyone publish, copy and adapt a set of grading rules, such as "for lawyers".

- **Today:** Custom rubrics exist, but each is private to its owner.
- **Why more people would use it:** Each author brings their own audience.
- **What we found:** Skills helped very unevenly by field: 51.9 points in healthcare, but 4.5 in software. ([SkillsBench study](https://arxiv.org/html/2602.12670v1) · [SkillBench guide](https://github.com/AliA1997/skillbench/blob/main/docs/GUIDE.md))
- **First version:** Five hand-picked rubrics with a copy button, before allowing public uploads.
- **Effort:** Small · **Running cost:** $0 · **Score:** 7/9

### 21. Assessment Invite Link

Send someone a coding assessment by link and get back a readable summary.

- **Today:** The app has C# and Python assessments, but no way to invite someone.
- **Why more people would use it:** One employer or bootcamp brings many people. It could become a paid feature.
- **What we found:** CodeSignal already sells AI skills assessments, which suggests demand. ([CodeSignal: AI skills assessments](https://codesignal.com/agentic-assessments/) · [SkillBench guide](https://github.com/AliA1997/skillbench/blob/main/docs/GUIDE.md))
- **First version:** One link and one downloadable summary. Call it practice, because results made in a browser can be faked.
- **Effort:** Medium · **Running cost:** Near zero · **Score:** 7/9

### 22. Mastery Path

Earn named ranks by finishing assessments, passing the security lab and reaching an A grade.

- **Today:** The pieces exist separately, with nothing joining them.
- **Why more people would use it:** Ranks give people a next step and something to show.
- **What we found:** Inspired by *menkyo kaiden*, the Japanese licence for full mastery of an art; Japan Search lists 392 items for the phrase. This is inspiration, not proof of demand. ([Japan Search results](https://jpsearch.go.jp/csearch/jps-cross?csid=jps-cross&keyword=%E5%85%8D%E8%A8%B1%E7%9A%86%E4%BC%9D))
- **First version:** Three ranks on the profile page. Do not call it a certificate.
- **Effort:** Small · **Running cost:** $0 · **Score:** 6/9

### 23. Give One, Get One

Review another person's skill and earn a human review of yours.

- **Today:** Manual review exists, but only for your own use.
- **Why more people would use it:** Every user has a reason to invite another.
- **What we found:** No direct evidence found. The main risk is too few reviewers at first.
- **First version:** Three questions per review. Match the first 20 people by hand.
- **Effort:** Small · **Running cost:** $0 · **Score:** 6/9

### 24. Classroom Code

A teacher shares a code, students submit work, and the class sees common mistakes without names.

- **Today:** Assessments exist, but there is no class view.
- **Why more people would use it:** One teacher can bring in 30 users.
- **What we found:** Interest in a teaching skill hints at demand. Talk to three teachers first. ([Hacker News: "Socratic Tutor" skill](https://news.ycombinator.com/item?id=50438261))
- **First version:** One code, one list, one export. Adults only at first.
- **Effort:** Medium · **Running cost:** Near zero · **Score:** 6/9

### 25. Team Shelf

A shared list of a company's skills showing owner, grade, last check and near-duplicates.

- **Today:** Accounts are personal, with no teams.
- **Why more people would use it:** This is the most natural paid plan: individuals stay free and teams pay.
- **What we found:** About 28% of listed skills were duplicates in one analysis. ([Analysis of 4,784 public skills](https://pradeep.md/2026/02/03/ai-agent-skills-database.html) · [The New Stack: team skill libraries (sponsored post)](https://thenewstack.io/engineering-team-skills-library/))
- **First version:** Offer it to five teams as a paid trial before building it.
- **Effort:** Large · **Running cost:** Low · **Score:** 7/9
