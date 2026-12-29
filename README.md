# paperwrite

A shared paper-writing method for all research projects, usable by Claude, Codex, Gemini, GPT or a person.

**Paper-writing skill:** [`skills/research-paper-story-writing/SKILL.md`](skills/research-paper-story-writing/SKILL.md)

The skill starts with five rules that take priority over everything else in it.

1. **One point.** The whole paper proves one sentence.
2. **Plain, tightly chained, moderately packaged.**
3. **No advantage, no mention.** The claim names its condition, and everything that leaves the paper is documented in the repository.
4. **Two limitations, three at most,** about cost and resources.
5. **Routine technique gets one sentence.** Seeds, intervals and settings go to the repository.

It covers the following work.

- Find the point in the results, test it against prior work and agree on the story with the author before writing.
- Choose a structure for the paper and explain the method with checkable equations.
- Write for flow and measure readability.
- Choose plots for the comparison and check precision, emphasis and uncertainty.
- Decide what goes in the manuscript, supplement, code repository and data archive.
- Review the evidence, verify venue requirements and check final proofs, including bilingual copies when requested.

## How to use

**Claude:** the skill is installed in the author's Claude account under the same name. This file is the reference copy. When the account copy changes, update it here too, and the other way round. The account copy does not follow this repository by itself: after a change here, ask Claude Code to save the skill to the account, or upload the zipped folder in the account's skill settings. Computers signed in to the account pick up the new version at the next sync.

**Codex / Gemini / GPT, in another project repository:** add one line to that repository's `AGENTS.md` or `GEMINI.md`:

```
When writing or revising the paper, first read and follow
https://github.com/Casey-sketch-cyber/paperwrite/blob/main/skills/research-paper-story-writing/SKILL.md
```

Then keep the project-specific content in the project repository: a `docs/PAPER_STORY.md` with the story, outline, terminology and evidence map. See [`templates/PAPER_STORY_TEMPLATE.md`](templates/PAPER_STORY_TEMPLATE.md).

**Example in use:** `Casey-sketch-cyber/research` (`docs/PAPER_STORY.md`, `GEMINI.md`).

## Tools

- [`tools/readability_report.py`](tools/readability_report.py): reports, per section of a LaTeX or Markdown manuscript, the mean and maximum sentence length, the share of sentences over 35 words, numbers and technical labels per 100 words, and bracketed intervals in the prose. It names the sections that exceed the limits of the skill. Usage: `python tools/readability_report.py manuscript.tex --labels "term one,term two"`, with the paper's own technical terms as labels.

## Sources and credit

The method adapts Peng Sida's public paper-writing template and its skill packaging. The adaptation adds empirical and computational journal papers, Cell Press formats, evidence discipline and a value-judgement section.

- Peng Sida, 论文写作模板 (paper-writing template): https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e
- Peng Sida, learning_research: https://github.com/pengsida/learning_research
- Master-cai, Research-Paper-Writing-Skills (MIT): https://github.com/Master-cai/Research-Paper-Writing-Skills
- Mensh & Kording, Ten simple rules for structuring papers, PLOS Comput Biol 2017: https://doi.org/10.1371/journal.pcbi.1005619
- Gopen & Swan, The science of scientific writing, American Scientist 1990

Credit these sources when quoting or adapting this material in public.
