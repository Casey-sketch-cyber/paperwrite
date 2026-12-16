# paperwrite

A shared paper-writing method for all research projects, usable by Claude, Codex, Gemini, GPT or a person.

**Paper-writing skill:** [`skills/research-paper-story-writing/SKILL.md`](skills/research-paper-story-writing/SKILL.md)

The skill covers the following work.

- Plan a paper around one contribution and map its claims to evidence.
- Choose a structure for the paper and explain the method with checkable equations.
- Edit prose for flow and keep consequential negative findings visible.
- Choose plots for the comparison and check precision, emphasis and uncertainty.
- Decide what goes in the manuscript, supplement, code repository and data archive.
- Review the evidence, verify venue requirements and check final proofs, including bilingual copies when requested.

## How to use

**Claude:** the skill is installed in the author's Claude account under the same name. This file is the reference copy. When the account copy changes, update it here too, and the other way round.

**Codex / Gemini / GPT, in another project repository:** add one line to that repository's `AGENTS.md` or `GEMINI.md`:

```
When writing or revising the paper, first read and follow
https://github.com/Casey-sketch-cyber/paperwrite/blob/main/skills/research-paper-story-writing/SKILL.md
```

Then keep the project-specific content in the project repository: a `docs/PAPER_STORY.md` with the story, outline, terminology and evidence map. See [`templates/PAPER_STORY_TEMPLATE.md`](templates/PAPER_STORY_TEMPLATE.md).

**Example in use:** `Casey-sketch-cyber/research` (`docs/PAPER_STORY.md`, `GEMINI.md`).

## Tools

- [`tools/readability_report.py`](tools/readability_report.py): reports, per section of a Markdown manuscript, the mean and maximum sentence length, the share of sentences over 35 words, numbers per 100 words and technical labels per 100 words. Usage: `python tools/readability_report.py manuscript.md`. Edit the `LABELS` list for each paper.

## Sources and credit

The method adapts Peng Sida's public paper-writing template and its skill packaging. The adaptation adds empirical and computational journal papers, Cell Press formats, evidence discipline and a value-judgement section.

- Peng Sida, 论文写作模板 (paper-writing template): https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e
- Peng Sida, learning_research: https://github.com/pengsida/learning_research
- Master-cai, Research-Paper-Writing-Skills (MIT): https://github.com/Master-cai/Research-Paper-Writing-Skills
- Mensh & Kording, Ten simple rules for structuring papers, PLOS Comput Biol 2017: https://doi.org/10.1371/journal.pcbi.1005619
- Gopen & Swan, The science of scientific writing, American Scientist 1990

Credit these sources when quoting or adapting this material in public.
