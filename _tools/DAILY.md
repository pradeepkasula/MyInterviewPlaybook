# Daily question runs

Each run adds about 5 new questions to every track, commits, and pushes. A cycle is 30 runs; after Day 30 the runs stop until a new cycle is started.

## Tracks

| Track folder | Source | How questions are added |
|---|---|---|
| spring, springboot, java, jakartaee, hibernate, aws, graphql, ai, aiengineering, react | `_src/<track>/<topic>.md` | add `### Q:` blocks, then run `build_qa.py` |
| systemdesign | `_src/systemdesign/practice.md` (the guide at `systemdesign/index.html` is hand-written; do not edit its questions) | same as above |
| coupang | `coupang/index.html` (company prep catalog) | no daily questions |

A track is listed in `TRACKS` in `_tools/build_qa.py`. To add a track: add a `TRACKS` entry (name, blurb, `grad` class, `foot`), a gradient class `.g-<x>` and its `.mono` colour in `assets/landing.css`, a card in the root `index.html`, and at least one `_src/<track>/<topic>.md`.

## One run

1. `python -I _tools/qindex.py stats` to see the tracks and topics, and read `_tools/daily-log.json` for the last day number.
2. For each track, read the question lines of that track and related tracks (`grep -h '^### Q:' _src/<track>/*.md`, and the systemdesign guide for design topics).
3. Write 5 questions per track: 1 Beginner, 1 Intermediate, 1 Experienced concept or coding question, and 2 Experienced real-world scenarios ("this broke in production, how do you diagnose and fix it, what is the best long-term solution"). Put each under the matching topic file and section (`## Beginner`, `## Intermediate`, `## Experienced`), at the end of the section. Add a new topic file when no topic fits. Rotate topics so every topic grows over the cycle.
4. Question line format: `### Q: <question> {theory|coding|scenario|design}`, then a concise model answer in Markdown. Do not put code blocks or indented bullets between numbered list items (the list numbering restarts).
5. `python -I _tools/qindex.py check --closest`. It must exit 0. Also read the closest matches it prints and reword or replace any question that asks the same thing as an existing one, even in other words.
6. `python -I _tools/build_qa.py` to regenerate the HTML.
7. `python -I _tools/qindex.py log <N> <YYYY-MM-DD>` to append the day to `_tools/daily-log.json`, then `python -I _tools/qindex.py build` to record every question in `_tools/question-index.json`. Log comes first, because build marks the new questions as known.
8. Commit with `Day N (YYYY-MM-DD): add interview questions` and push to `main`.
