---
name: "research-paper-story-writing"
description: "Plan, draft, revise, shorten or review research papers so that each one argues a single clear point in plain language. Use for any work on a paper or manuscript: argument, title, abstract, introduction, method, equations, figures, results, limitations, supporting information and submission proofs. Also use when the user asks what the paper's point is, whether the contribution is enough or why a draft is hard to read, and for requests such as 写论文, 改论文, 审稿, 论文逻辑 or 论文润色."
---

# Research paper story writing

Based on Peng Sida's public paper-writing template (pengsida.notion.site, github.com/pengsida/learning_research) and its skill packaging (github.com/Master-cai/Research-Paper-Writing-Skills, MIT). Adapted for empirical, computational and policy-relevant journal papers, not only CV/ML conference papers. When quoting or adapting it in public, credit the source.

Core belief: a paper is accepted for its **story**: what new understanding readers gain, why it was not available before, and why the evidence is convincing. Get the story right before writing any sentence. Be meticulous ("如切如磋，如琢如磨"): revise the outline and the English sentences again and again, and judge whether readers will understand.

## The five rules

Read these first. The author set them after rejecting a draft that was correct but unreadable: 28 pages, 12 tables, intervals all over the results and no point that a reviewer could name. The approved rewrite had 14 pages, one table and one point. Where another section seems to disagree with a rule, the rule wins. A written requirement of the venue wins over both.

### Rule 1. One point

Write the point as one sentence that someone outside the field understands. Put it in the title, the abstract, the first page and the conclusion. Every section, figure, table and experiment is there to prove that sentence. What does not help leaves the paper, however much work it took.

*Why:* a paper breaks through at one place. A reviewer who cannot say after the first page what the paper claims stops looking for reasons to accept it.

*Check:* complete "This shows that ..." for each section, figure and table. If the answer is not a step of the argument, the item goes.

### Rule 2. Plain, tightly chained, moderately packaged

- **Plain (通俗易懂).** Name the method, the baselines and the quantities with everyday words that say what they do, such as "averaging" or "oldest age". Use no internal codes and no stacks of nouns. Give the idea before the equation, and say the equation again in words after it.
- **Chained (环环相扣).** Each paragraph answers a question that the one before it raised, and a section can end on the question that the next one answers. The reader never has to ask why a passage is there.
- **Packaged (适度包装).** Show the work from its best side. Lead with the surprising finding. Give gains as percentages. Put a measure that a layperson grasps next to the technical one (the share of runs finished without a fall, next to the return). Name the practical benefits, and end on one sentence to remember. Packaging is choice and order. It never makes a claim larger than its evidence.

*Check:* someone outside the project reads the abstract and the introduction once and retells the argument in three sentences.

### Rule 3. No advantage, no mention

A task, metric or variant on which the method shows no advantage does not go into a method paper. Cut the passage; softer wording does not help. No method wins everywhere, no paper can test everything, and a reader who meets three exceptions forgets the finding.

Cutting is fair, and safe for the authors, when three things hold. Reviewers do open the repository.

1. **The claim names its condition.** "When a late reaction is costly, ..." stays true of everything that was run, including what was cut. The condition stands in the abstract, the method and the conclusion.
2. **Inside that condition, nothing is picked.** Averages cover every setting that was run there, the weak ones included. A gain that lies within the uncertainty of the runs is described that way, in words.
3. **The rest is public.** It goes into an experiment-details document in the repository (Section 8), with the negative results and the criteria that were not met. The paper points there in one sentence: "Detailed results and additional tasks are documented in the code repository."

If a result contradicts the claim inside its condition, narrow the claim until it is true. Two things always stay in the paper: a harm that users of the method would meet ("It reduces the seam error but blurs the texture near sharp folds"), and a missed primary endpoint that was publicly registered.

Some negative results are the point itself. "The usual method guesses better and still controls worse" is a finding, and it leads. In an empirical study, read "no advantage" as "no bearing on the question": a clear "no" to the research question is the result.

### Rule 4. Two limitations, three at most, about cost and resources

Name what the study could not afford, such as tests on physical hardware, computing time for larger models or long field recordings. Say what the missing work would take, and what you would do with more resources.

*Why:* a technical limitation invites the question "then why did you not fix it?". A cost answers that question.

Technical conditions are not hidden. They stand where the reader needs them. An assumption appears once in the method, where it is used. The range of use is a statement of purpose: "The rule is made for robots whose run can be ruined by a late reaction."

*Check:* each limitation is true, names a resource, and would not disappear with one more script.

### Rule 5. Routine technique gets one sentence

Seeds, repetitions, confidence intervals, data splits, hyperparameters and software versions are what every careful group does. Give them one summarising sentence in the setup, one in a caption ("Error bars in all figures show 95% confidence intervals") and a pointer to the repository. Good papers do the same: "For each experiment, we perform six runs with different seeds, and shade the 90% confidence intervals" ([Bouteiller et al., ICLR 2021](https://arxiv.org/abs/2010.02966)).

In running text, use one or two numbers per paragraph, as percentages, ratios or plain counts ("two out of three runs"). Leave out bracketed intervals, seed numbers, p-values and test names.

Two exceptions. A technique that is itself the contribution, or that changes how a result is read, gets its sentence: "The two policies used to choose the parameter do not take part in the main comparison." In fields that judge a paper by its estimates, such as medicine or economics, the headline estimate keeps its interval.

### The rules on one example (invented)

> **Before.** Across five seeds (11–15), the detector missed 12.6% [11.3, 13.9] of the leaks versus 25.1% [23.0, 27.4] for the threshold rule (Δ = −12.5 [−15.1, −10.2]). On plastic pipes, no improvement was observed (−0.4 [−2.9, 2.2]).
>
> **After.** Our detector misses half as many leaks as the threshold rule (Table 2).

The abstract and the method say that the detector is made for metal pipes, which carry the sound of a leak. The plastic pipes, the seeds and the intervals are in the experiment-details document.

## 0. How to judge value (applies throughout)

- Judge incremental value, not absolute originality. State exactly what the paper **adds** relative to named prior work: overcomes a limitation, tests a claim at scale, gives a new metric/framework, gives new findings, reframes a problem, or offers a more effective method.
- Similar prior work is context, not a reason to stop. Name the closest work and give the precise remaining difference.
- Do not write "first", "novel" or "unprecedented" unless a documented literature search supports it. Prefer "we show/quantify/test".
- A conditional result ("helps when X") is a contribution. The condition is part of the point, not an apology for it.
- **When the point feels thin, make the evidence thicker, not the method more complicated.** Look for a more direct test of the cause, a second system, or a measure that a layperson grasps. The runs you already have often contain it. A component added for weight only gives reviewers something to attack.
- No paper is perfect. Do not stall on an unavailable validation. Bound the claim and use the evidence you have.

## 1. Workflow

For a new paper or a full rewrite, use the sequence below. For a smaller revision, start with the requested section and check the claims it affects. Respect the author's source format and the venue's required order.

1. **Find the point in the results.** List each change that the method makes and what it brings on its own. The change that brings most of the gain is the point; the others are implementation. For a study, ask which single answer would change what readers do.
2. **Test the point.** Read the closest prior work and write down the exact difference. Check that the result holds on runs that did not shape the method. Compare like with like: if the claim is "the better guess controls worse", judge the same rule for its guesses and for its control.
3. **Tell the author the story and wait for a clear yes** before writing. Tell the whole argument in the author's language in about ten plain sentences: the problem, the usual answer, what you found instead, the reason, what you do about it, the evidence, the sentence to remember. Then name the weak spots and the decisions that are the author's to make. A "好" that comes with another question asks for more explanation; it is not approval.
4. **Key content map** (Section 2), with the evidence that each claim needs (Section 6).
5. **Figure 1 sketch**, when helpful. Show the change that explains the result.
6. **Introduction, Methods, Results**: for each, the outline first, then the draft with its figures and tables. Record unresolved details in working notes.
7. **Related work.** Check the positioning against the closest papers and revise the gap if necessary.
8. **Abstract and title**, written last from the finished story.
9. **Adversarial review** (Section 9), repeated until no major rejection risk remains.
10. **Readability pass, last** (Section 8). Every accuracy fix adds qualifiers and counts, so a paper that passed review can still be hard to read. Repeat this pass whenever the venue changes.

**Choose the reading order separately from the drafting order.** The headings alone should show the mechanism, the comparison that tests it and the answer. Two orders for a methods paper with a flexible format:

- *Method-led:* Introduction → Related work → Proposed method → Experiments and results → Discussion and conclusion.
- *Finding-led,* when a common belief fails: Introduction → Related work → The problem and the usual method → Why the usual method fails → Our method → Experiments → Discussion → Conclusion. By the time the method arrives, the reader wants it.

In an empirical paper, follow the research question and design. Separate the conclusion or integrate related work into the introduction when the venue calls for it.

Example timeline for a four-week deadline:
- Week −4: fix the story, the contributions with their motivation, and the list of evidence; draft the Introduction.
- Week −3: freeze Figure 1; draft the Methods framework; send the Introduction and Methods to the supervisor.
- Week −2: draft Results, Abstract and Related work.
- Week −1: revise the text, check figures and proofs, and prepare any required graphical abstract or demo.

## 2. Key content map for a full paper

| Key content | Question to answer | Feeds |
|---|---|---|
| **The point** | What is the one sentence, and under which condition does it hold? | Everywhere |
| Task / question | What does the paper do, and for which application or decision? | Intro |
| Target quantity | Which metric, quantity or decision should improve? | Intro |
| Surface failure | What do current methods, standards or claims visibly fail to do? | Intro |
| Root cause | Why do they fail? Name the underlying technical or conceptual reason. | Intro |
| Our solution | What did we build or measure that removes that cause? | Intro, Methods |
| Why it works | What property of the solution addresses the root cause? | Intro, Methods |
| New understanding (新认知) | What do readers now know that they did not before? | Abstract, Intro, Discussion |
| Evidence | Which result supports each item above? | Results |
| What leaves the paper | Which results do not carry the point, and where are they documented? | Repository |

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
2. What is our contribution: a new valuable task or question, a new metric, a new problem formulation, a new technique, or new evidence?
3. Why does it solve the challenge, and what new understanding does it bring? (most important)
4. How can describing prior approaches lead the reader naturally to this challenge and understanding?

**Then forward**, about one paragraph per step. This chain works well when a common belief fails:

1. **The practical problem** in everyday words, ending in one question.
2. **The natural answer**, told fairly, with the promise it makes ("the better we know X, the better we do Y").
3. **What we found instead**, with one concrete case and one or two numbers.
4. **The reason**, told as a small scene: what happens when you err one way, and what happens when you err the other way. Point to Figure 1.
5. **How this changes the question**, and the method that follows from the new question. Say what adopting it costs.
6. **The evidence** in one paragraph, then two or three contributions. Each has a bold label (a finding, a rule, evidence) and is a verifiable claim that serves the point.

If a step can be removed without leaving a gap, remove it.

Openings: for a niche task, define it ("X aims to estimate Y from Z") and give its applications. For a familiar task, open with the application. For a new setting, give the general task's importance, then "This paper focuses on the specific setting of ...". When possible, state the unresolved failure and its reason in the first paragraph.

When the paper improves on a line of methods, let each step lead to the challenge we actually solve: "Traditional approaches [do X], [achieving Y]. However, they [limitation] because [reason]. To address this, recent work [does X']... However, [limitation] because [reason]." For a new problem: "Achieving X requires meeting several challenges. First... Second... Finally..." If our key insight has roots in older work, cite that lineage; it signals soundness.

Solution paragraph:
> In this paper, we propose/quantify [name] for [task]. The basic idea is illustrated in Figure 1. Our key idea is [one sentence a reader can follow]. Specifically, [concrete steps]. In contrast to previous approaches, [advantage and why it works].

The Introduction must say concretely what was done, not only abstract insight. Explain a sequence of design changes through the technical obstacle each resolves. Preserve a simple baseline when its failure is evidence for the mechanism.

## 4. Abstract / Summary and title

Follow the chain of the introduction, one or two short sentences per step: problem → usual answer and why it falls short → what we found and why → what we do → what it brings, with two to four numbers → the sentence to remember.

Plain-language abstract (learned when a correct abstract was still hard to read, even in translation):
- No internal labels or symbols (strategy codes, ΔX, A_min, dataset codes). Name things in words.
- Define the core new metric in one plain sentence ("how much larger a home would need to be to work as well").
- Keep only the numbers that establish the main result, as percentages or shares, each with its comparator. Never invent a comparator or infer significance from a change in means. Flag missing information in author notes.
- For a comparison, say what is compared and which way it errs before giving the size ("the 45 m² rule would rule out smaller homes that work; the two disagree in about half of cases"). Give a range together with what it ranges over.
- State the condition under which the point holds. Test the title and abstract together: a gain on one measure supports a claim about that measure. Drop any broader promise the experiments do not establish.
- Recheck the venue's word limit. Cut announcements such as "This limitation is discussed in the supplement."

Title:
- If the point fits into four or five words, lead with it and let the subtitle name the problem and the setting.
- Name the problem or capability that changed. Use a metric in the title only if the measurement itself is the contribution. Test whether the title still describes the work without internal method or experiment codes.
- The title decides which reviewers you attract. Empirical journals (Cell Press style) favour a declarative finding ("X does Y only when Z") over a method name.

## 5. Methods

Pre-writing: list the modules. For each, answer how it works, why it is there and why it works. Sketch the pipeline figure.

Structure:
- **The problem and the usual method first**, in the notation that your method will use. The reader then has to learn only the one change.
- **Overview:** setting in one or two sentences, then the core contribution, then the figure, then one sentence per subsection.
- **Each subsection** has three elements. Draft the design first, then add the other two:
  1. **Motivation**, problem-driven: "A remaining challenge is...", "Previous methods have difficulty in..."
  2. **Design:** data structures plus the forward process. "Given [input], we first..., then..., finally obtain [output]."
  3. **Technical advantage:** why this design helps.
- Say in a sentence where each parameter value comes from, and what the method does in the simplest cases ("Without delay, the robot behaves exactly as it would with the original policy").
- Give the choices needed to interpret the comparison: what varies, what is held fixed and what counts as one sample. Explain any setting chosen on the evaluation data. Other implementation details go to the repository (Section 8), and derivations that the argument does not need go to an appendix.

### Making a computational method checkable

- Trace one example from the input representation through the distinctive operation to the output. Give an equation or precise pseudocode wherever words leave multiple plausible implementations. Useful targets include the update rule, a constraint, the evaluation metric and the aggregation over samples.
- Introduce each equation with the question it answers. Define symbols, dimensions or units, index ranges and boundary cases that matter. Explain the effect of the operation in words ("In words, ..."). Check the expression against the implementation on a small example, including a case at the boundary.
- For example, three runs per item can yield one mean per item followed by paired differences between methods. Identify the independent items and how you calculated uncertainty. Verify the actual order of averaging, ratios and thresholding before writing the formula. Avoid decorative textbook equations and invented objectives for training-free methods.

Afterwards, reverse-outline the methods. Every sentence's purpose must be clear to the reader: why are we doing this? Keep terms consistent; never rename a concept midway.

## 6. Results / Experiments

Plan the evidence from the claims: one validation analysis per contribution, and an ablation or sensitivity analysis for each causal claim about a module. Without an isolating comparison, describe the observed change and qualify the explanation.

Open the section with the questions it answers, one per subsection. Three are usually enough:
1. Is it better than the usual approach, on more than one system? (comparisons and replication)
2. Does it hold under realistic conditions? (recorded data, harder data, an application scenario; this has large impact)
3. Is it really the proposed change that brings the gain? (one change at a time, then the key parameter alone)

Writing the results:
- Each subsection heading states a finding, and the text gives the evidence. Order the subsections by the story, not by the order the experiments were run.
- **Test the cause directly.** An intervention, such as giving the controller a wrong value on purpose and counting the failures, convinces more than a correlation. If an explanation does not repeat on new runs, leave it out.
- Give the baselines the settings that suit them best, and say so in a sentence.
- Answer the questions of a careful reader in one clause each: why two averages differ slightly, or whether the ranking survives an equally tuned baseline. If held-out data informed a choice, say so and give the result without those data. A sweep over held-out cases remains a post-hoc analysis.
- Captions identify what the panels compare, the unit, any transformations and how to read the marks. Keep production history, export settings and reviewer-facing explanations out of captions. Follow venue rules for disclosures and attribution.

Numbers in Results:
- The prose says what happened, why it matters and roughly how large it is; figures and tables hold the values. Never copy a table row into a sentence.
- Open each paragraph with the finding; put denominators and procedural qualifiers after the main clause unless they set an essential scope.
- One headline number per claim and one comparison per sentence. Any exact value kept in the text uses the same decimals as the table.
- Define fixed configurations and experiment arms once in the setup under short everyday names, then use only the names.
- Link subsections with one sentence saying why the next check follows ("We designed these conditions ourselves. Does the gain hold on recorded data?").
- Split sentences with nested parentheses and dashes.
- The Introduction's contribution list holds at most one quantitative fact per item and does not repeat the Abstract.
- Every number removed from the text must remain in a readable table, in the paper or in the repository document.

### Tables and data figures

- Give each figure one step of the argument, and let its caption open with that step. One summary table is often enough for the paper; the full tables go to the repository.
- Choose the graphic from the comparison. For a few discrete methods, use grouped bars with a meaningful zero baseline when magnitude matters. Show uncertainty where supported. Use lines for an ordered variable such as budget or step count. Keep scatter plots for associations, paired plots for within-item changes and interval plots for effects. Never connect unrelated method names into a trend. Check whether an average hides failure cases.
- In an empirical study with many estimated differences, consider a forest plot with a reference line, and distinguish any prespecified practical margin from zero. In an AI-methods paper, readers expect one bar per method or a line along an ordered variable; show the same intervals as error bars rather than as a forest plot.
- For qualitative comparisons, align cases, viewpoints, crops and display scales across methods. Pick the case by a fixed rule, such as the median gain, and state the rule. Keep examples separate from evidence about frequency.
- Use the same descriptive names in the figures, prose and tables. Give units and the preferred direction in headers. Match the precision of repeated exact results. Select it by metric so rounding preserves meaningful distinctions, particularly near thresholds.
- Compute contrasts, rankings and decisions from the underlying estimates. If only rounded means are available, report them as supplied. Do not reconstruct an exact paired difference, test result or interval from the printed cells.
- Where allowed, use restrained bold for the proposed method's focal results or for column bests. State which convention applies and treat ties consistently. Bold for column bests marks the best value also where it is not ours. Report significance only from a stated test.
- Check the rendered figure and table at final size. Verify axis limits, legends, labels, error bars, symbols, clipping and grayscale contrast. Follow venue typography and table rules.

### Framework figures

- The reader should be able to trace inputs, the distinctive operation and outputs. Use short labels, position and a consistent visual cue to identify the change. Put implementation detail in the method. Keep dimensions or parameters in the diagram when they explain the transformation.
- If the problem itself is hard to picture, give it its own figure: a small worked example with a few items and steps saves a page of text.
- Use the author's editable source and preferred tools when specified. The following workflows are options.
- If using [FigGenie](https://github.com/Sleepy-Avacado/FigGenie-paper-diagram-skill) (MIT), prepare the brief and specification, draw an original SVG in points, run `check.py` and inspect the rendered PNG. Use `embed_fonts.py` and `export_pdf.py` for PDF, and `svg2pptx.py` for an editable presentation. Check for inherited shadows. Apply its print defaults only if consistent with the venue. Use other papers as design references without copying their artwork.
- For PowerPoint or Keynote, keep shapes, text and arrows editable. Insert thumbnails as images. Keep the editable source with the project and export to the required format. Reserve plotting scripts for data figures. Check label sizes at print scale and add symbols for cues that would otherwise depend on colour alone.
- Decide figure placement from the venue template and reading order.

## 7. Related work and Discussion

Related work:
1. List the closest papers first. Missing one is a common rejection reason.
2. Choose 2–4 topics. For each: scope → representative approaches → limitation relevant to our challenge → how we differ (mechanism, assumption or scale, not marketing).
3. For the closest paper, say exactly what it needs that we do not, or the other way round.

Discussion. For a method paper, three short paragraphs are enough; an empirical paper adds how its answer compares with earlier studies and which decision it changes.
- **What the results mean.** Restate the key idea as new understanding and connect it to what other fields already know.
- **How to use it.** Say what a reader has to change, which setting to start from and when the method pays off. The range of use belongs here, stated as advice.
- **Limitations** (Rule 4).

Conclusion: return to the opening question, answer it, and end on the sentence to remember.

Wording that keeps the claims right:
- Distinguish an untested explanation from a measured cause ("The likely reason is ..."). Measured alignment supports a claim about alignment; a claim about preference needs human judges.
- When a non-inferiority test fails, say that non-inferiority was not established. Check the interval and prespecified margin before drawing further conclusions.
- Describe routine scope choices such as hardware or one test geometry once in Methods. Drop defensive inventories of unattempted work, labels such as "scope boundary" and promises to explain a weakness elsewhere.

## 8. Paragraph and sentence craft

- **One paragraph, one message.** The first sentence states the message: the pyramid principle, with the claim on top and support below.
- **Self-contained nouns.** Define every new term before use. Ask whether the reader knows this word at this point.
- **Sentence flow.** Each sentence continues the previous one through cause, contrast, consequence, refinement or example. If it does not, add a transition. A new noun appearing abruptly breaks flow.
- **Reverse outlining after each section.** Write the thesis, every topic sentence and the support points. Check that topic → thesis and support → topic. Rewrite or delete paragraphs that do not map.

### Readability and flow (measure it; structure alone does not guarantee it)

Peng's method makes the opening sentence of each paragraph right. Readers also need each paragraph to *close*, and each sentence to be easy to parse. Sources: Mensh & Kording, "Ten simple rules for structuring papers" (PLOS Comput Biol 2017); Gopen & Swan, "The science of scientific writing" (1990).

**Paper level**
- **Write for a reader new to the topic**, and hold as few named quantities as possible.
- **No zig-zag.** One topic in one place, and one name per concept. Names in the prose match the figure labels. Never reuse a name for a different sample.

**Paragraph level: context → content → conclusion**
- The first sentence says what the paragraph is about and links to what came before.
- The middle holds the evidence, with only the numbers that carry the claim.
- End the paragraph on the implication or the observation that carries it. Remove empty summaries and bare pointers. Do not force a takeaway onto each step of a procedure.
- **Test:** the first and last sentences of every paragraph, read alone, give the whole argument.

**Sentence level (Gopen & Swan)**
- Old information first, new information last: the end of a sentence carries the emphasis.
- Keep the subject and verb close; put the action in the verb, not in an abstract noun.
- One idea per sentence. Split any sentence that carries a claim, a qualifier and a mechanism.
- Explain each concept in everyday terms before introducing a label. Say what the metric measures and which direction is better. Keep symbols close to equations and tables.
- No more than three nouns in a row; prefer active voice, including in Methods.

**Meaning before magnitude**
- When comparing against a benchmark, name both classifications and the direction of disagreement, then give the rate.
- Say what kind of benchmark it is (a normative proposal versus a statutory rule), and that a classification test is not a model of a regulator's decision.
- For a negative or diagnostic result that stays in the paper, lead with the question it answered ("could a quick geometry-only prediction replace layout testing? No"). Scope the conclusion to what was tested.

**Limits (prose only, without tables, captions, displayed equations and citations)**

| Measure | Limit | Approved draft | Rejected draft |
| --- | --- | --- | --- |
| Mean sentence length, any section | 20 words, better 15 | 13–19 | 16–23 |
| Longest sentence | 40 words | 39 | 46 |
| Numbers per 100 words, any section | 5, better 3 | up to 4 | up to 9 |
| Bracketed intervals in the prose | 0 | 0 | 23 |
| The project's own technical terms per 100 words | 1 | 0 | 4 |
| Words, main text | as few as the argument allows | 4,400 | 6,000 |

The last two columns show one paper after and before its rewrite. The rejected draft had met the older, looser limits for sentences and numbers. So treat the limits as a smoke alarm: they find dense passages, but only a retelling (Rule 2) shows that the paper is understood. A correct qualification takes priority over a limit, and an empirical study whose answer is an estimate may need up to 8 numbers per 100 words.

Measure with [`tools/readability_report.py`](https://github.com/Casey-sketch-cyber/paperwrite/blob/main/tools/readability_report.py), which reads LaTeX and Markdown: `python tools/readability_report.py manuscript.tex --labels "term one,term two"`. List the project's own terms in `--labels`.

### What goes where: paper, repository, supplement, archive

Assign each item by asking who needs it and what they are trying to check.

- **Main text.** The reasoning, the decisive comparisons and the definitions. A reader should be able to evaluate the central argument without running code.
- **Experiment-details document in the repository** (for example `docs/EXPERIMENT_DETAILS.md`). Everything the paper leaves out: a table that maps the names in the paper to the names in the code, settings, seeds, intervals, the result of every method under every condition, how parameters were chosen, the criteria fixed before the runs and whether they were met, further tasks with their negative results, and open points. Generate its tables from the result files with a script.
- **Reproducibility guide in the repository.** Commands, paths, environments, configurations, pinned revisions, checksums and troubleshooting. Explain what a checksum verifies wherever a reader needs one.
- **Supporting information**, where the venue or field expects it. Give each item a question the main text raises, and define units, samples and labels locally. Cite each item in the paper and check both directions.
- **Data archive.** Check current venue and field requirements. Map each reported finding to its necessary underlying data, metadata and methods, including required image examples. Distinguish recalculating statistics from measured values, measuring again from source images, and rerunning the generator. Identify the smallest sufficient download for each task and test it in a clean directory. A successful table rebuild establishes only that step.

Use the same names and sample counts in all places. When moving material, verify the surviving claims, citations and cross-references. Respect rights, anonymity and the requested release status. A reserved DOI or saved draft alone does not establish public availability.

### Let tests guard the paper

Numbers drift when a paper is rewritten. Keep a small test file next to the manuscript that
- recomputes every number and ranking in the text from the result files, including those written in words ("two out of three", "the best rule under all six patterns");
- fails on internal code names, bracketed intervals, seed numbers, "novel" and "for the first time";
- checks the length of the abstract, that every reference is cited, that every figure is mentioned, and that the experiment-details document is up to date.

### Optional division of work for a full revision
1. One writer rewrites the Abstract and Introduction as the style model.
2. A co-writer revises the other sections against a per-paragraph table of "opening link → closing takeaway".
3. A reviewer who did not write the draft, such as a second model, checks claims, logic and mathematics in one pass and references, translation and layout in another. The reviewer also runs the readability tool and the first-and-last-sentence test. Verify each comment against the data before changing the text.
4. Optionally, a cold read: a reader with no context, such as a fresh chat, states the main finding in two sentences and lists the sentences they had to reread.

### Writing and revising with LLM help

- When drafting from scratch, plan sections, then paragraphs, then key sentences. A Chinese outline can guide English prose. Write each sentence from its outline line, then polish it ("把这句改得更学术、更简洁: ..."). Clear paragraphs come from repeatedly revised outlines.
- To revise a passage, identify its point and reverse-outline it. Ask whether the outline says what we want to say and where the logic jumps. Improve the outline, then write it back into English.
- For sentence flow, check each pair of sentences: does the second continue the first? If not, is there a transition? Is any new noun abrupt?

## 9. Adversarial self-review (before every submission)

Keep this review in working notes. **First check the five rules.**

| In the draft | Rule | Repair |
|---|---|---|
| The abstract lists several findings, or three causes of equal weight | 1 | Keep the one that brings the gain; the others serve it or go |
| A figure or table that no step of the argument needs | 1 | Move it to the repository document |
| A term that only the project team knows | 2 | Use an everyday word; map it to the code name in the repository |
| A paragraph that the previous one did not ask for | 2 | Reorder, add the missing question, or cut |
| "However, on task X the method did not improve" | 3 | Name the condition in the claim and move X |
| A claim that a result in the repository contradicts | 3 | Narrow the claim |
| A limitation that one more experiment would remove | 4 | Run it, or state it as the range of use |
| Two numbers and an interval in one sentence | 5 | Keep one ratio and point to the figure or table |

Then answer each relevant question. Cite the evidence and record whether the claim is supported, needs revision or requires further analysis.

1. **Contribution:**
   - What new knowledge do readers gain?
   - Is the failure we address meaningful and not trivial?
   - Is the idea non-obvious, or is the gain predictable?
   - Which novelty type do we claim: task, metric, pipeline, module, design choice, finding or insight?
2. **Clarity:**
   - Can readers understand the method from the text and reproduce the stated results using the indicated materials?
   - Does every module have a motivation?
   - Are terms and notation consistent? Do prose names match the figure labels?
   - Does each headline number have a clear comparator?
   - Does reading paragraph openings and endings reveal the argument? Where do long sentences or dense numbers impede it?
3. **Strength of results:**
   - Is the gain or finding meaningful, not marginal?
   - Is it consistent across datasets and settings inside the stated condition?
   - Is every claim still true of the results that left the paper? Can a reader find those results from the paper?
4. **Completeness:**
   - Are the key comparisons, baselines and metrics present?
   - Are the sensitivity analyses there?
   - Is the data challenging and representative enough?
5. **Soundness:**
   - Is the setting realistic?
   - Are any assumptions unreasonable?
   - Is it robust without per-case tuning?

**Evidence check.** Trace each original result to a versioned table, dataset or analysis output. Verify external claims against the original paper or authoritative record: read at least the abstract of every work whose content the text describes. For references, match authors, title, venue, year and DOI to the same edition, and look for the published version of each preprint. Check page ranges against the official proceedings or publisher. Preserve article numbers and leave unavailable pages unset. Keep unresolved checks in review notes.

Use co-author or reviewer feedback when available. Resolve a criticism by checking the evidence and changing only what the evidence warrants.

## 10. Venue formats (verify against the live author guide)

Use these notes for planning. Verify current article-type requirements before delivery. Keep journal rules separate from the author's preferred proof layout.

**Arabian Journal for Science and Engineering** (Springer Nature; from an archived guide of May 2025):
- Abstract of 150–250 words without undefined abbreviations; 4–6 keywords; decimal headings with at most three levels.
- LaTeX preferred, with the Springer Nature template and its `iicol` option. Submit all source files and a compiled PDF.
- "Statements and Declarations" are compulsory; a submission without them is returned.
- The reference list holds only works that are published or accepted. Replace each preprint, or mention it only in the text.
- Four suggested reviewers with a PhD and an institutional address, from different institutions and countries, none from the authors' countries, with no conflict of interest and no joint research in the last two years.
- ORCID "if available". The use of a language model is documented in the Methods section; AI-assisted copy editing need not be declared.
- Supplementary files are cited as "Online Resource 1" and need a caption.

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
- Judged on soundness, not novelty. Report estimates with their uncertainty as the journal asks.
- Abstract of 300 words or fewer; no keywords.
- Funding, competing interests and data availability go in the submission form. Never put funding in the manuscript or Acknowledgments.
- Figures are uploaded separately, with captions in the text after first citation.
- Match the journal's supporting-information labels to the actual file types. Check each end caption against the corresponding file.
- Disclose AI tools used in the research itself (e.g. code), not only for language editing.
- Table titles go above the tables. No coloured text or graphics in tables; the LaTeX template allows cell shading. Bold and underline are allowed; explain any highlighting in a table note.

**CV/ML conferences:** Abstract → Introduction with a contributions list → Related work → Method → Experiments (comparison, ablation, demo) → Conclusion with limitations.

## 11. Deliver the requested revision

- For a focused edit, return usable prose or edit the requested source directly. Keep outline labels, evidence maps, editorial queries and self-review outside the manuscript.
- For a full revision, tell the author in their language what the point is now, what left the paper and where each item went, which claims are weaker than they look, and which decisions are open. Never drop a study without saying so.
- Maintain one authoritative manuscript source in the chosen format. For a LaTeX project, keep the source and bibliography synchronized and compile through resolved citations and cross-references. Inspect the PDF for missing glyphs, overflow, illegible panels, broken equations and misplaced captions. Distinguish an illustrated reading proof from any submission build with separate figures.
- If the author checks the paper in another language, build that copy from the same revision, in natural prose and not word by word. Match claims, numbers, units, figure and table references, panel names and the strength of conclusions across languages. Check the rendered files independently. Respect any private-review designation.
- Before delivery, compare the title, author information, analysis labels, supporting-file names, data statement and actual availability across the manuscript and requested submission files. Report exactly what was built and checked. Preparing files or a draft conveys no permission to publish them.
