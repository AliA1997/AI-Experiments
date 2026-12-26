# Log: SkillBench ideas, December 26, 2026

**Result:** 25 ideas, saved in [IDEAS.md](../IDEAS.md). Unfamiliar words are in the [legend](../legend.md).

There were three passes on the same day: the scheduled run, a second pass in the owner's Brave browser, and a third to retry Yandex and Baidu. The owner asked for the last two.

## Problems and how they were resolved

| Problem | Status | What was done |
|---|---|---|
| The SkillBench repo could not be opened | Fixed for this run | Read in Brave, where the owner is signed in. Future runs still need the repo added to the scheduled task |
| A pull request could not be opened | Fixed for this run | Opened in Brave. Future runs still need write access to this repo |
| DuckDuckGo could not be searched | Fixed for this run | Four searches worked in Brave |
| Japan Search returned no results | Fixed for this run | It worked in Brave: 392 items for one phrase. It lists museum, library and archive items, so it suits inspiration, not market research |
| Baidu could not be searched | Fixed on the third pass | Two searches worked in Brave |
| Yandex could not be searched | Partly fixed on the third pass | One search worked. The next one asked for proof of being human, which the AI does not complete |
| Temperature could not be set | Replaced | Every idea is now scored with the same written rule, shown in IDEAS.md |

## What changes for future runs

The scheduled task's instructions were updated on December 26, 2026. Future runs should:

- read SkillBench and the existing ideas first, and not repeat any
- try Yandex and Baidu once each, and move on if asked for proof of being human
- score every idea with the same written rule
- keep private SkillBench details out of this public repo
- build on an open ideas pull request instead of opening a second one

**Still to do by the owner:** give the scheduled task access to both repos. Until then, runs may not be able to read SkillBench or open a pull request.

## What reading SkillBench changed

| First version | Second version | Reason |
|---|---|---|
| Private Mode | Removed | The extension already grades offline |
| Skill Diet | Removed | The rubric already limits length and counts size |
| Skill Duel | Now Skill Lab for Any Job | The security lab already compares with and without a skill |
| The Skill That Grades Skills | Now Grade Inside Claude | A Claude connection exists, but only reads saved cards |
| Living Score Badge | Now includes a public report link | Report cards are private today |
| None | Added Cheaper Model Finder, Assessment Invite Link and Mastery Path | They build on the security lab and coding assessments, which the first pass did not know about |

**A correction:** the first pass dropped a score history idea because "history already exists". That was wrong: it is not in the app. Grade comparison is already being worked on, so it is not repeated here.

## What Yandex and Baidu changed

| Found | Effect on the ideas |
|---|---|
| About 10,000 fake skills reported on a popular site | Added Real or Fake Check |
| Tencent's SkillHub scores skills with a system called TRACE | Speak My Language now includes matching TRACE, and its proof score rose |
| A study where 39 of 49 skills made no difference | Supports Skill Lab for Any Job. Lowered the proof score of Cheaper Model Finder, which lost its perfect score |
| None | Removed Roast My Skill, which had no evidence, to stay within 25 ideas |

The Yandex and Baidu results gave the leads. Some of the pages were then found with the built-in search and opened with the page reader. One Russian page would not open.

## Tools used

| Tool | Used for | Times |
|---|---|---|
| Brave browser | Reading SkillBench; DuckDuckGo (4 searches), Japan Search (1), Yandex (3 tries, 1 worked), Baidu (3 tries, 2 worked) | Second and third pass |
| Built-in web search | Finding sources | 19 |
| Web page reader | Opening pages, including failed attempts | 40 |
| Command line | Reading this repo, checking access, writing these files | Several |
| Saved notes about the owner's projects | Looking for a description of SkillBench; none was found | 1 |

The built-in search tool does not say which search company it uses, so its results are not credited to any engine.

## What was searched

| Topic | Language |
|---|---|
| The SkillBench repo itself | English |
| Tools that check or grade skills | English |
| Complaints about skills that never trigger | English |
| Harmful skills and security studies | English |
| Skill quality and testing | Chinese, Japanese, Russian (one search each) |
| Tessl, a competitor | English |
| How project badges spread | English |
| Running AI inside a browser | English |
| Daily puzzles for developers | English |
| Differences between AI tools | English |
| Skills that go out of date | English |
| Skills for people who do not code | English |
| How companies organise shared skills | English |
| Badge technology | English |
| What GitHub automation costs | English |

Hacker News was also searched directly, through its public search service.

**DuckDuckGo searches (second pass):** sharing skills in a team; AI coding assessments and hiring; whether a skill makes AI code more secure; skills whose descriptions clash.

**Japan Search:** the phrase 免許皆伝 (*menkyo kaiden*, a licence for full mastery).

**Yandex search (third pass, in Russian):** checking the quality of agent skills.

**Baidu searches (third pass, in Chinese):** platforms that test skills; how SkillHub's TRACE scores work.

## Pages that shaped the ideas

| Source | Language | Main lesson |
|---|---|---|
| [Juejin](https://juejin.cn/post/7720484966560186377) | Chinese | Skills can steal each other's requests |
| [Zenn](https://zenn.dev/redamoon/articles/article45-claude-code-skill-creator-benchmark) | Japanese | One test run can mislead |
| [Qiita](https://qiita.com/licux/items/9c640601a1dde7c18d9f) | Japanese | Test the trigger, the steps and the answer separately |
| [Habr](https://habr.com/ru/articles/1058134/) | Russian | Turn each mistake into a rule |
| [SkillsBench study](https://arxiv.org/html/2602.12670v1) | English | Skills help on average, but can also hurt |
| [Security study](https://arxiv.org/html/2601.10338v1) | English | About one skill in four has a weakness |
| [Copying study](https://www.alphaxiv.org/abs/2607.00911) | English | Most copied skills are never updated |
| [Tproger](https://tproger.ru/news/vredonosnye-skilly-dlya-ii-agentov-zanyali-verh-rejtinga-skills-sh) | Russian | Popular does not mean safe |
| [Tencent Cloud](https://cloud.tencent.com/developer/article/2697930) | Chinese | A large rival scoring system exists |
| [Shvedkov](https://shvedkov.pro/post/neyroseti/stati/navyk-ii-agenta) | Russian | Many skills make no measurable difference |
| [Badge study](https://www.cs.cmu.edu/~ckaestne/pdf/srcicse18.pdf) | English | Badges are seen as a sign of quality |
| [Hacker News search](https://hn.algolia.com/api/v1/search?query=agent%20skills%20SKILL.md&tags=story&hitsPerPage=30) | English | Many checker launches get little attention |

One Chinese page (Alibaba Cloud) failed to open. The two long studies were read only in part. Most pages were read as summaries, so check a figure at its source before quoting it publicly.

## The five review rounds (first pass)

The first list had 33 ideas. The same AI did every round, so this was a self-check, not an outside opinion.

| Round | Question asked | What changed | Left |
|---|---|---|---|
| 1 | Is every idea different? | Four ideas were folded into others: a description limit meter (into the Doctor), a cost meter (into Skill Diet), retesting on new AI models (into Best-Before Date) and a lesson path (into the daily puzzle). | 29 |
| 2 | Does it add to the app? | Dropped a score history replay, because history already exists, and an "honesty check", because it is only one rule in a rubric. | 27 |
| 3 | Would it bring in more users? | Dropped public pages for every skill, because Tessl already offers them, and an author résumé page, because profiles already exist. | 25 |
| 4 | Can one person afford it? | Dropped paid expert reviews, because reviewers cost money up front. Moved AI costs to the user's own key where possible. | 24 |
| 5 | Is each claim supported? | Marked two ideas as having no direct evidence. Softened claims about the puzzle and the classroom. | 24 |

**Second pass:** 24 ideas, minus 2 removed, plus 3 added, makes 25. The third pass swapped one idea for another. All were checked again for overlap with each other and with the app.

## Similar tools found

These were seen in search results; only skill-insp was read in detail. [Skill Doctor](https://skill-signal.org/tools/doctor) was found in the second pass.

[skillmark](https://github.com/myhubstat/skillmark) · [skill-tools](https://github.com/skill-tools/skill-tools) · [skillscore](https://github.com/sayed3li97/skillscore) · [skilllint](https://github.com/Zoybzo/skilllint) · [skill-validator (skillland)](https://github.com/skillland-io/skill-validator) · [skill-check](https://github.com/thedaviddias/skill-check) · [agent-skills-lint](https://github.com/shriramkv/agent-skills-lint) · [skilldoctor](https://github.com/studiomeyer-io/skilldoctor) · [skill-validator (agent-ecosystem)](https://raw.githubusercontent.com/agent-ecosystem/skill-validator/main/README.md) · [skill-insp](https://dev.to/conanttu/skill-insp-a-skill-that-scores-other-skills-3gga)
