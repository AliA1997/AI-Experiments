# Log: SkillBench ideas, December 26, 2026

**Result:** 24 ideas, saved in [IDEAS.md](../IDEAS.md). Unfamiliar words are in the [legend](../legend.md).

## What went wrong

| Problem | What it means | What was done instead |
|---|---|---|
| The SkillBench repo could not be opened | The task was not given access to it | Used the SkillBench notes already in this repo |
| This repo could be read but not changed | The scheduled run could not open a pull request | It was opened afterwards through the owner's signed-in browser, at the owner's request |
| DuckDuckGo, Yandex and Baidu could not be searched | Their robots rules do not allow automated reading, and this was respected | Searched in Chinese, Japanese and Russian with the built-in search tool |
| Japan Search returned no results | The page loaded without results, and its data service does not allow automated reading. It is also a catalogue of museums and archives, not a general search engine | Read Japanese developer sites instead |
| Temperature could not be set | This run has no control for it | Steadiness came from fixed rules and five review rounds |

## Tools used

| Tool | Used for | Times |
|---|---|---|
| Built-in web search | Finding sources | 17 |
| Web page reader | Opening pages, including the failed attempts above | 34 |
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
| [Badge study](https://www.cs.cmu.edu/~ckaestne/pdf/srcicse18.pdf) | English | Badges are seen as a sign of quality |
| [Hacker News search](https://hn.algolia.com/api/v1/search?query=agent%20skills%20SKILL.md&tags=story&hitsPerPage=30) | English | Many checker launches get little attention |

One Chinese page (Alibaba Cloud) failed to open. The two long studies were read only in part. Most pages were read as summaries, so check a figure at its source before quoting it publicly.

## The five review rounds

The first list had 33 ideas. The same AI did every round, so this was a self-check, not an outside opinion.

| Round | Question asked | What changed | Left |
|---|---|---|---|
| 1 | Is every idea different? | Four ideas were folded into others: a description limit meter (into the Doctor), a cost meter (into Skill Diet), retesting on new AI models (into Best-Before Date) and a lesson path (into the daily puzzle). | 29 |
| 2 | Does it add to the app? | Dropped a score history replay, because history already exists, and an "honesty check", because it is only one rule in a rubric. | 27 |
| 3 | Would it bring in more users? | Dropped public pages for every skill, because Tessl already offers them, and an author résumé page, because profiles already exist. | 25 |
| 4 | Can one person afford it? | Dropped paid expert reviews, because reviewers cost money up front. Moved AI costs to the user's own key where possible. | 24 |
| 5 | Is each claim supported? | Marked two ideas as having no direct evidence. Softened claims about the puzzle and the classroom. | 24 |

## Similar tools found

These were seen in search results; only skill-insp was read in detail.

[skillmark](https://github.com/myhubstat/skillmark) · [skill-tools](https://github.com/skill-tools/skill-tools) · [skillscore](https://github.com/sayed3li97/skillscore) · [skilllint](https://github.com/Zoybzo/skilllint) · [skill-validator (skillland)](https://github.com/skillland-io/skill-validator) · [skill-check](https://github.com/thedaviddias/skill-check) · [agent-skills-lint](https://github.com/shriramkv/agent-skills-lint) · [skilldoctor](https://github.com/studiomeyer-io/skilldoctor) · [skill-validator (agent-ecosystem)](https://raw.githubusercontent.com/agent-ecosystem/skill-validator/main/README.md) · [skill-insp](https://dev.to/conanttu/skill-insp-a-skill-that-scores-other-skills-3gga)
