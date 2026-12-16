---
name: "research-paper-story-writing"
description: "Plan, draft, revise or review research papers, especially empirical studies and AI methods. Use for the argument, section structure, equations, figures, reporting results, supporting information and submission proofs."
---

# Research paper story writing

Based on Peng Sida's public paper-writing template (pengsida.notion.site, github.com/pengsida/learning_research) and its skill packaging (github.com/Master-cai/Research-Paper-Writing-Skills, MIT). Adapted for empirical, computational and policy-relevant journal papers, not only CV/ML conference papers. When quoting or adapting it in public, credit the source.

Core belief: a paper is accepted for its **story**: what new understanding readers gain, why it was not available before, and why the evidence is convincing. Get the story right before writing any sentence. Be meticulous ("如切如磋，如琢如磨"): revise the outline and the English sentences again and again, and judge whether readers will understand.

## 0. How to judge value (applies throughout)

- Judge incremental value, not absolute originality. State exactly what the paper **adds** relative to named prior work: overcomes a limitation, tests a claim at scale, gives a new metric/framework, gives new findings, reframes a problem, or offers a more effective method.
- Similar prior work is context, not a reason to stop. Name the closest work and give the precise remaining difference.
- Do not write "first", "novel" or "unprecedented" unless a documented literature search supports it. Prefer "we show/quantify/test".
- A conditional, honest result ("helps only for X under Y") is a contribution. Report negative results and failures plainly, and turn them into understanding.
- No paper is perfect. Do not stall on an unavailable validation. Bound the claim, state the scope, and use the evidence you have.

## 1. Workflow

For a new paper, use the sequence below to plan the work. For a revision, start with the requested section or artifact and check the claims it affects. Respect the author's source format and the venue's required order.

**Decide what the reader needs to learn.** Write the advance in one sentence and identify its strongest test. Keep only distinct contributions that change what readers can do or know. Treat the benchmark, diagnostics and engineering steps as supporting evidence unless each has an independent contribution and test.

**Choose the reading order separately from the drafting order.** For a methods paper with a flexible format, a useful five-part outline is Introduction → Related work → Proposed method → Experiments and results → Discussion and conclusion. Put the closest alternatives and the unresolved technical difference before the method. Separate the conclusion or integrate related work into the introduction when the venue or argument calls for it. In an empirical paper, follow the research question and design. Check that a reader can locate the mechanism, the comparison that tests it and the answer from the headings alone.

1. **Key content map** (Section 2). For a new paper, complete it before drafting.
2. **Figure 1 sketch**, when helpful. Show the change that explains the result (Section 6).
3. **Story and Introduction outline**: think backward, then forward (Section 3). At the same time, list the evidence each claim needs (Section 6).
4. **Methods outline, then Methods draft.** Record unresolved details in working notes.
5. **Results/Experiments outline, then draft**, with figures, tables and captions.
6. **Polish Figure 1 and make the teaser or graphical abstract.**
7. **Related work.** Check the positioning against the closest papers and revise the gap if necessary.
8. **Adversarial review** (Section 9); revise the Introduction, Methods and Results.
9. **Abstract/Summary** (Section 4), written last from the finished story.
10. **Title** (Section 4).
11. **Repeat review and revision** until no major rejection risk remains.
12. **Readability and flow pass, last** (Section 8, "Readability and flow"). Every accuracy fix adds qualifiers, counts and intervals, so a paper that passed review can still be hard to read. Measure and repair readability after the final accuracy round, and again whenever the venue changes.

Example timeline for a four-week deadline
- Week −4: fix the story, the contributions with their motivation, and the list of evidence; draft the Introduction.
- Week −3: freeze Figure 1; draft the Methods framework; send the Introduction and Methods to the supervisor.
- Week −2: draft Results, Abstract and Related work.
- Week −1: revise the text, check figures and proofs, and prepare any required graphical abstract or demo.

## 2. Key content map for a full paper

| Key content | Question to answer | Feeds |
|---|---|---|
| Task / question | What does the paper do, and for which application or decision? | Intro part 1 |
| Target quantity | Which metric, quantity or decision should improve? | Intro part 1 |
| Surface failure | What do current methods, standards or claims visibly fail to do? | Intro part 2 |
| Root cause | Why do they fail? Name the underlying technical or conceptual reason. | Intro part 2 |
| Our solution | What did we build or measure that removes that cause? | Intro part 3 |
| Why it works | What property of the solution addresses the root cause? | Intro part 3 |
| Extra contributions | Secondary findings, tools, scenarios | Intro part 4 |
| New understanding (新认知) | What do readers now know that they did not before? | Abstract, Intro, Discussion |
| Evidence | Which result supports each item above? | Results |

Introduction parts:
1. Task, application and target.
2. How current approaches work, their surface failure and its root cause.
3. Our solution and why it addresses the cause.
4. Extra contributions.
5. What the experiments or analyses show.

### Mapping for non-ML papers

Peng's template speaks of technical challenges, SOTA and ablations. Translate:

| ML/CV term | Empirical / computational science equivalent |
|---|---|
| Task | Research question plus the decision it informs (policy, design, practice) |
| SOTA method fails | Current standards, rules of thumb, prior studies or tools cannot answer the question, or answer it only in narrow cases |
| Technical reason | Why: missing variable (time, geometry, heterogeneity), small or unrepresentative samples, unverifiable outputs, a wrong unit of analysis |
| Our pipeline/technique | Metric, framework, model, dataset or corpus-scale analysis |
| Comparison experiments | Against alternative methods, baselines, existing rules, or published claims (including replication) |
| Ablations | Sensitivity analyses: assumptions, parameters, components removed |
| Demo / harder data | Application scenario, transfer to new data or setting, case study |

## 3. Introduction

**Backward first** (answer in writing):
1. What problem do we solve, and why is there no well-established solution? (most important)
2. What are our contributions: a new valuable task or question, a new metric, a new problem formulation, a new technique, or new evidence?
3. Why do they solve the challenge, and what new understanding do they bring? (most important)
4. How can describing prior approaches lead the reader naturally to this challenge and understanding?

**Then forward**: task → prior approaches and their challenge → our contributions → their advantages and new understanding → evidence.

Opening variants:
- **V1.** For a niche task: define the task ("X aims to estimate Y from Z"), then give its applications.
- **V2.** For a familiar task: open with the application directly.
- **V3.** For a new setting (recommended): the general task's importance, then "This paper focuses on the specific setting of ...".
- **V4.** When possible: state the unresolved failure and its reason in the first paragraph.

Challenge paragraphs, for an existing problem: "Traditional approaches [do X], [achieving Y]. However, they [limitation] because [reason]. To address this, recent work [does X']... However, [limitation] because [reason]." Each step leads to the challenge we actually solve. If our key insight has roots in older work, cite that lineage; it signals soundness.

For a new problem: "Achieving X requires meeting several challenges. First... Second... Finally..."

Solution paragraph:
> In this paper, we propose/quantify [name] for [task]. The basic idea is illustrated in Figure 1. Our key idea is [one sentence a reader can follow]. Specifically, [concrete steps]. In contrast to previous approaches, [advantage and why it works]. Another advantage is [...].

The Introduction must say concretely what was done, not only abstract insight.

Explain a sequence of design changes through the technical obstacle each resolves. Preserve a simple baseline when its failure is evidence for the mechanism.

Then give a short evidence summary and a contributions list (2–4 items, each a verifiable claim).

## 4. Abstract / Summary and title

Before writing the abstract, answer:
- What is the problem, and why is it unsolved?
- What is the contribution?
- Why does it work?
- What is the advantage, and what is the new understanding?

Template V2 (recommended): task → challenge of prior approaches (around the challenge we solve) → one-sentence insight → one or two sentences on the contribution that realises it (name the technique; no step-by-step detail; no jumps) → benefits → key quantitative evidence.

Template V3, for several contributions: one sentence per contribution, each naming its advantage.

Plain-language abstract (learned when a correct abstract was still hard to read, even in translation):
- Follow context → gap → "Here we" → results → answer to the gap (Mensh & Kording).
- No internal labels or symbols (strategy codes, ΔX, A_min, dataset codes). Name things in words.
- Define the core new metric in one plain sentence ("how much larger a home would need to be to work as well").
- Keep the estimates that establish the main result. Identify the comparator and give the available uncertainty. Flag missing information in author notes. Never invent a comparator or infer significance from a change in means.
- For a comparison, say what is compared and which way it errs before giving the size ("the 45 m² rule would rule out smaller homes that work; the two disagree in about half of cases"). Give a range together with what it ranges over.
- Recheck the venue's word limit. Give space to a failed primary endpoint, a material harm or a trade-off that changes the answer. Keep secondary diagnostics with their evidence in Results. Cut announcements such as “This limitation is discussed in the supplement.”
- Test the title and abstract together. A gain on one measure supports a claim about that measure. Drop any broader promise the experiments do not establish.

Title:
- Name the problem or capability that changed. Use a metric in the title only if the measurement itself is the contribution. Test whether the title still describes the work without internal method or experiment codes.
- The title decides which reviewers you attract.
- Make it informative: technique, task and problem solved.
- Empirical journals (Cell Press style) favour a declarative finding ("X does Y only when Z") over a method name.

## 5. Methods

Pre-writing:
- List the modules. For each, answer: how does it work, why use it, and why does it work? A table or mind map helps.
- Sketch the pipeline figure.

Structure:
- **Overview:** setting in one or two sentences, then the core contribution ("Inspired by [..], we ... Our innovation is ..."), then the figure, then one sentence per subsection.
- **Each subsection** has three elements:
  1. **Motivation**, problem-driven: "A remaining challenge is...", "Previous methods have difficulty in..."
  2. **Design:** data structures plus the forward process. "Given [input], we first..., then..., finally obtain [output]."
  3. **Technical advantage:** why this design helps.
- Draft the design first, then add the motivation and the advantage.
- Give the choices needed to interpret the comparison, including what varies, controls, the unit of analysis and how repeated runs enter the estimate. Explain any setting chosen on the evaluation data. Route other implementation details by purpose (Section 8).

### Making a computational method checkable

- Trace one example from the input representation through the distinctive operation to the output. Give an equation or precise pseudocode wherever words leave multiple plausible implementations. Useful targets include the update rule, a constraint, the evaluation metric and the aggregation over samples.
- Introduce each equation with the question it answers. Define symbols, dimensions or units, index ranges and boundary cases that matter. Explain the effect of the operation in words. Check the expression against the implementation on a small example, including a case at the boundary.
- For example, three runs per item can yield one mean per item followed by paired differences between methods. Identify the independent items and how you calculated uncertainty. Verify the actual order of averaging, ratios and thresholding before writing the formula. Avoid decorative textbook equations and invented objectives for training-free methods.

Check the methods afterwards:
- Reverse-outline them.
- Every sentence's purpose must be clear to the reader: why are we doing this?
- Keep terms consistent; never rename a concept midway.

## 6. Results / Experiments

Plan the evidence from the claims:
- **Claims → contributions → one validation analysis per contribution.**
- Match each causal claim about a module to an ablation or sensitivity analysis. Without an isolating comparison, describe the observed change and qualify the explanation.

Answer three questions:
1. Is it better than, or different from, the alternatives? (comparisons and replication)
2. Does each component or assumption matter? (ablations and sensitivity)
3. How far does it go? (harder data, a new setting, an application scenario; this has large impact)

Writing the results:
- In journal Results, each subsection heading states a finding (a claim), and the text gives the evidence.
- Order the subsections by the story, not by the order the experiments were run.
- Captions identify what the panels compare, the unit, any transformations, uncertainty and how to read the marks. Keep production history, export settings and reviewer-facing explanations out of captions. Follow venue rules for disclosures and attribution.
- Report uncertainty, independent sample counts, and material failures. Identify prespecified tests separately from post-hoc checks. Track which data informed tuning and whether a tested setting was adopted. A retrospective sweep on held-out cases remains a post-hoc analysis. If it informed selection, disclose reuse and reassess independence.

Numbers and readability in Results (agreed with Gemini after a dense draft):
- The prose says what happened, why it matters and roughly how large it is; tables hold the exact values and secondary metrics. Never copy a table row into a sentence.
- Open each paragraph with the finding; put denominators and procedural qualifiers after the main clause unless they set an essential scope.
- Support each claim with at most one headline estimate, usually the primary metric's difference with its CI, and point to the table for the rest.
- One quantitative comparison and at most one bracketed interval per sentence; split multi-metric or multi-cohort comparisons.
- Give magnitude with plain ratios, multiples or rounded percentages ("about 45%", "five times the margin"). Any exact estimate kept in the text uses the same decimals as the table, so text and table never look inconsistent.
- Define fixed configurations and experiment arms once in Methods under short names (cohort, varied factor, table), then use only the names.
- Put robustness checks, exclusions and pilot corroborations in a short, signposted closing paragraph after the main result.
- Link Results subsections with one sentence saying why the next check follows.
- Split sentences over about 40 words or with nested parentheses and dashes.
- The Introduction's contribution list holds at most one quantitative fact per item (one figure or one paired contrast) and does not repeat the Abstract.
- In an empirical study with many estimated differences, consider a forest plot with a reference line, and distinguish any prespecified practical margin from zero. In an AI-methods paper, readers expect one bar per method or a line along an ordered variable; show the same intervals as error bars rather than as a forest plot.
- Use the prose budget in Section 8 to spot dense passages. Keep essential estimates and uncertainty readable in the text or a cited table. Check the table again after any move.

### Tables and data figures

- Choose the graphic from the comparison. For a few discrete methods, use grouped bars with a meaningful zero baseline when magnitude matters. Show uncertainty where supported. Use lines for an ordered variable such as budget or step count. Keep scatter plots for associations, paired plots for within-item changes and interval plots for effects. Never connect unrelated method names into a trend. Check whether an average hides failure cases.
- For qualitative comparisons, align cases, viewpoints, crops and display scales across methods. Explain the selection rule. Keep examples separate from evidence about frequency.
- Use the same descriptive names in the figures, prose and tables. Give units and the preferred direction in headers. Match the precision of repeated exact results. Select it by metric so rounding preserves meaningful distinctions, particularly near thresholds.
- Compute contrasts, rankings and decisions from the underlying estimates. If only rounded means are available, report them as supplied. Do not reconstruct an exact paired difference, test result or interval from the printed cells.
- Where allowed, use restrained bold for the proposed method's focal results or for column bests. State which convention applies and treat ties consistently. A highlighted proposed result can be worse on another metric. Report significance only from a stated test.
- Check the rendered figure and table at final size. Verify axis limits, legends, labels, error bars, symbols, clipping and grayscale contrast. Follow venue typography and table rules.

### Framework figures

- The reader should be able to trace inputs, the distinctive operation and outputs. Use short labels, position and a consistent visual cue to identify the change. Put implementation detail in the method. Keep dimensions or parameters in the diagram when they explain the transformation.
- Use the author's editable source and preferred tools when specified. The following workflows are options.

- If using [FigGenie](https://github.com/Sleepy-Avacado/FigGenie-paper-diagram-skill) (MIT), prepare the brief and specification, draw an original SVG in points, run `check.py` and inspect the rendered PNG. Use `embed_fonts.py` and `export_pdf.py` for PDF, and `svg2pptx.py` for an editable presentation. Check for inherited shadows. Apply its print defaults only if consistent with the venue. Use other papers as design references without copying their artwork.
- For PowerPoint or Keynote, keep shapes, text and arrows editable. Insert thumbnails as images. Keep the editable source with the project and export to the required format. Reserve plotting scripts for data figures. Check label sizes at print scale and add symbols for cues that would otherwise depend on colour alone.
- Decide figure placement from the venue template and reading order.

## 7. Related work and Discussion

Related work:
1. List the closest papers first. Missing one is a common rejection reason.
2. Choose 2–4 topics.
3. For each topic: scope → representative approaches → limitation relevant to our challenge → how we differ (mechanism, assumption or scale, not marketing).

Discussion/Conclusion:
- Restate the problem and key idea, the strongest evidence, and the practical impact or new understanding.
- Ask what would change the conclusion or decision. State the disadvantage, the conditions under which it occurs and its consequence. Distinguish an untested explanation from a measured cause. When a non-inferiority test fails, say that non-inferiority was not established. Check the interval and prespecified margin before drawing further conclusions.
- Describe routine scope choices such as hardware, one test geometry or an excluded downstream operation once in Methods. Return to one in Discussion only if it affects the inference. If the claim concerns preferences, missing human evaluation matters. If it concerns measured alignment, avoid implying a preference result.
- Drop defensive inventories of unattempted work, labels such as “scope boundary” and promises to explain a weakness elsewhere. Retain required limitations sections and evidence that narrows or contradicts the main conclusion.

**Example.** Suppose a method reduces seam error but misses a secondary texture criterion. Write “The method reduced seam error but missed the texture criterion near one fold.” Give the estimate, criterion and uncertainty in Results. If texture was a co-primary endpoint, also report the missed criterion in the abstract. Cut “this limitation is discussed below.”

## 8. Paragraph and sentence craft

- **One paragraph, one message.** The first sentence states the message: the pyramid principle, with the claim on top and support below.
- **Self-contained nouns.** Define every new term before use. Ask whether the reader knows this word at this point.
- **Sentence flow.** Each sentence continues the previous one through cause, contrast, consequence, refinement or example. If it does not, add a transition. A new noun appearing abruptly breaks flow.
- Transition words:
  - cause: thus, therefore, as a result
  - contrast: however, in contrast, although
  - example: for instance, such as
  - addition: moreover, furthermore
  - summary: in short, overall
- **Reverse outlining after each section.** Write the thesis, every topic sentence and the support points. Check that topic → thesis and support → topic. Rewrite or delete paragraphs that do not map.
- If flow stays weak, add temporary headers and explicit transitions while revising, and remove them later.

### Readability and flow (measure it; structure alone does not guarantee it)

Peng's method makes the opening sentence of each paragraph right. Readers also need each paragraph to *close*, and each sentence to be easy to parse. Sources: Mensh & Kording, "Ten simple rules for structuring papers" (PLOS Comput Biol 2017); Gopen & Swan, "The science of scientific writing" (1990).

**Paper level**
- **One central message**, written down in one sentence. Every section serves it; side threads (solver benchmarks, surrogate models, extra cohorts) shrink to a sentence or move to the supplement.
- **Write for a reader new to the topic**, and hold as few named quantities as possible.
- **No zig-zag.** One topic in one place, and one name per concept. Names in the prose match the figure labels; if the prose uses plainer names, map them once ("the figures label these 'Static', 'Form only' and 'Form + time'"). Never reuse a name for a different sample.

**Paragraph level: context → content → conclusion**
- The first sentence says what the paragraph is about and links to what came before.
- The middle holds the evidence, with only the numbers that carry the claim.
- End the paragraph on the implication or the observation that carries it. Remove empty summaries and bare pointers. Do not force a takeaway onto each step of a procedure.
- Each Results subsection opens with one clause saying why this question follows from the last answer ("Which homes, then, gain?").
- **Test:** the first and last sentences of every paragraph, read alone, give the whole argument.

**Sentence level (Gopen & Swan)**
- Old information first, new information last: the end of a sentence carries the emphasis.
- Keep the subject and verb close; put the action in the verb, not in an abstract noun.
- One idea per sentence. Split any sentence that carries a claim, a qualifier and a mechanism.
- Explain each concept in everyday terms before introducing a label. Say what the metric measures and which direction is better. Keep symbols close to equations and tables. On a first read, can someone unfamiliar with the project explain the result without looking up a code?
- No more than three nouns in a row; prefer active voice, including in Methods.

**Meaning before magnitude**
- When comparing against a benchmark, name both classifications and the direction of disagreement, then give the rate.
- Say what kind of benchmark it is (a normative proposal versus a statutory rule), and that a classification test is not a model of a regulator's decision.
- For a negative or diagnostic result, lead with the question it answered ("could a quick geometry-only prediction replace layout testing? No"). Mark any explanation the test did not check as a likely reason, and scope the conclusion to what was tested.

**Budget (prose only, excluding tables, captions, equations and citations)**

| Measure | Target |
| --- | --- |
| Mean sentence length | ≤ 25 words (about 20–23 is comfortable) |
| Sentences over 35 words | ≤ 15% (aim for under 5%) |
| Longest sentence | ≤ 40–50 words, except lists |
| Technical labels per 100 words in Results and Discussion | ≤ 2 |
| Numbers per 100 words in Results | ≤ about 8–12 |

Use these figures as diagnostics for English prose. A correct qualification takes priority over the budget. For Markdown, the repository provides `tools/readability_report.py`. For LaTeX, inspect rendered prose or a clean text export so markup and equations do not distort the counts.

### Main text, supplement, repository and archive

Assign each item by asking who needs it and what they are trying to check.

- **Main text.** Keep the reasoning, decisive comparisons, definitions and any adverse finding that changes the conclusion. A reader should be able to evaluate the central argument without running code.
- **Supporting information.** Give each item a question the main text raises. Supply the extra comparison, derivation, robustness check, failure example or underlying table that answers it. State what was tested and what the result changes. Define units, samples and labels locally. Omit a supplemental narrative when a labelled table or figure answers the question. Cite each item in the paper and check both directions.
- **Code repository.** Put commands, paths, environments, full configurations, pinned revisions, checksums and troubleshooting in a reproducibility guide. Retain settings essential to interpretation in the paper, with a stable pointer to implementation details. Explain what a checksum verifies wherever a reader needs one.
- **Data archive.** Check current venue and field requirements. Map each reported finding to its necessary underlying data, metadata and methods, including required image examples. Distinguish recalculating statistics from measured values, measuring again from source images, and rerunning the generator. Identify the smallest sufficient download for each task and test it in a clean directory. Index larger files by case and condition when useful. A successful table rebuild establishes only that step.
- Keep the same cohort names, seeds, analysis status and sample counts across all four places. When moving material, verify the surviving claims, citations and cross-references. Respect rights, anonymity and the requested release status. A reserved DOI or saved draft alone does not establish public availability.

### Optional division of work for a full revision
1. One writer rewrites the Abstract and Introduction as the style model.
2. A co-writer revises the other sections against a per-paragraph table of "opening link → closing takeaway".
3. The reviewer runs the budget script and the first-and-last-sentence test, checks every number and citation, and corrects any takeaway that overstates the evidence (e.g. a claim made from two showcase cases, or a mechanism applied to the wrong group).
4. Optionally, a cold read: a reader with no context, such as a fresh chat, states the main finding in two sentences and lists the sentences they had to reread.

### Writing with LLM help

- When drafting from scratch, plan sections, then paragraphs, then key sentences. For a local edit, identify the intended claim and revise in place. A Chinese outline can guide English prose.
- Write each sentence from its outline line, then polish with mixed Chinese and English prompts ("把这句改得更学术、更简洁: ..."), or ask for word choices. Finally polish it yourself.
- Refine the outline while writing: clear paragraphs come from repeatedly revised outlines.

### Revision loop for any section or paragraph

1. Identify the point of the passage. For longer revisions, reverse-outline its argument.
2. **Analyse:** does the outline express what we want to say (design and motivation)? Is the logic smooth? An LLM can help find jumps.
3. **Improve** the outline.
4. **Decode** it back into English.

For sentence flow, check each pair of sentences:
- Does the second continue the first?
- If not, is there a transition?
- Is any new noun abrupt?

## 9. Adversarial self-review (before every submission)

Keep this review in working notes. For each relevant question, cite the evidence and record whether the claim is supported, needs revision or requires further analysis.

1. **Contribution:**
   - What new knowledge do readers gain?
   - Is the failure we address meaningful and not trivial?
   - Is the idea non-obvious, or is the gain predictable?
   - Which novelty type do we claim: task, metric, pipeline, module, design choice, finding or insight?
2. **Clarity:**
   - Can readers understand the method from the text and reproduce the stated results using the indicated materials?
   - Does every module have a motivation?
   - Are terms and notation consistent?
   - Does each paragraph carry one message?
   - Does each headline number have a clear comparator? Does each limitation change the interpretation or address a venue requirement?
   - Does reading paragraph openings and endings reveal the argument? Where do long sentences or dense numbers impede it? Do prose names match the figure labels?
3. **Strength of results:**
   - Is the gain or finding meaningful, not marginal?
   - Is it consistent across datasets and settings?
   - Are adverse results visible in proportion to their importance? Are exploratory findings labelled consistently in all versions?
4. **Completeness:**
   - Are the key comparisons, baselines and metrics present?
   - Are the sensitivity analyses there?
   - Is the data challenging and representative enough?
5. **Soundness:**
   - Is the setting realistic?
   - Are any assumptions unreasonable?
   - Is it robust without per-case tuning?
   - Do the benefits outweigh the new limitations?

**Evidence check.** Trace each original result to a versioned table, dataset or analysis output. Verify external claims against the original paper or authoritative record. For references, match authors, title, venue, year and DOI to the same edition. Check page ranges against the official proceedings or publisher. Preserve article numbers and leave unavailable pages unset. Keep unresolved checks in review notes.

Use co-author or reviewer feedback when available. Resolve a criticism by checking the evidence and changing only what the evidence warrants.

## 10. Venue formats (verify against the live author guide)

Use these notes for planning. Verify current article-type requirements before delivery. Keep journal rules separate from the author’s preferred proof layout.

**Cell Press / iScience:**
- Summary of about 150 words, one paragraph, no references.
- Highlights: 3–4 bullets of 85 characters or fewer each.
- eTOC blurb and graphical abstract.
- Introduction → Results, with claim-style subsection headings → Discussion, including a "Limitations of the study" subsection.
- STAR Methods at the end: key resources table; resource availability (lead contact, materials, data and code availability); method details; quantification and statistical analysis.
- Supplemental information.
- Editors look for interdisciplinary significance and what the field now understands differently. ML components need strong benchmarking.

**MDPI:** Abstract of 200 words or fewer, IMRaD, Data Availability statement.

**PLOS ONE:**
- Judged on soundness, not novelty.
- Abstract of 300 words or fewer; no keywords.
- Funding, competing interests and data availability go in the submission form. Never put funding in the manuscript or Acknowledgments.
- Figures are uploaded separately, with captions in the text after first citation.
- Match the journal’s supporting-information labels to the actual file types. Check each end caption against the corresponding file.
- Disclose AI tools used in the research itself (e.g. code), not only for language editing.
- Table titles go above the tables. No coloured text or graphics in tables; the LaTeX template allows cell shading. Bold and underline are allowed; explain any highlighting in a table note.

**CV/ML conferences:** Abstract → Introduction with a contributions list → Related work → Method → Experiments (comparison, ablation, demo) → Conclusion with limitations.

## 11. Deliver the requested revision

- For a focused edit, return usable prose or edit the requested source directly. Keep outline labels, evidence maps, editorial queries and self-review outside the manuscript. For a full revision, summarize substantive changes and any unresolved evidence or author decisions in the user's language.
- Maintain one authoritative manuscript source in the chosen format. For a LaTeX project, keep the source and bibliography synchronized and compile through resolved citations and cross-references. Inspect the PDF for missing glyphs, overflow, illegible panels, broken equations and misplaced captions. Distinguish an illustrated reading proof from any submission build with separate figures.
- For bilingual review, generate both proofs from the same revision. Match claims, numbers, units, figure and table references, panel names and the strength of conclusions across languages. Check the rendered files independently. Respect any private-review designation.
- Before delivery, compare the title, author information, analysis labels, supporting-file names, data statement and actual availability across the manuscript and requested submission files. Report exactly what was built and checked. Preparing files or a draft conveys no permission to publish them.
