# Framework changes from student feedback, December 2026

A record of the changes made to the agent's instructions and sample reports between 18 and 30 December 2026, while reviewing the final reports of the course. Each change gives what was changed, why, and where to find it. No student is named, and no report is described in a way that would identify it.

## Background

Reviewing the first nine final reports showed problems that came up again and again, mostly about presentation rather than analysis:

- The abstract described what was done but not what we now know.
- The same result was given in many versions (with and without exclusions, several measures, several metrics), because the agent made each one easy to produce.
- Too many numbers in `Results`: intervals, p-values and fit statistics for every check.
- Figures in different styles, figures that replotted data already shown, and figures that did not show the result their question was answered by.
- The test used was not named, or was drawn in a way that did not match it (a paired comparison drawn as two separate groups).
- A reader could not say what one data point was: the measurement was described only in axis labels or footers.
- The `Discussion` did not come back to the references in the `Introduction`.
- Design constraints that limit every result appeared only in `Limitations`.
- In a few reports, the analysis could tell us little about the world, because the model was fitted to simulated or constructed data.

Several of these problems were also present in the happiness sample report, which the instructions pointed students to as the model.

## Changes to the instructions

| Date | Commit | Change | Why |
| --- | --- | --- | --- |
| 18 Dec | `ae18bee` | Step 4: before running a test, draw a figure from simulated or schematic data showing what the test does and what a result either way would look like. The figure goes in the appendix. | So that the user understands the test before trusting its result. Simulated data, so the figure is not a look at the answer. |
| 18 Dec | `7fe04f8` | Step 4: before running a test, the agent asks the user to explain in their own words what it estimates, what it assumes and what a result would mean, and runs it only once the explanation is right. | Agreement is not understanding. Several reports used methods whose authors could not have explained them. |
| 18 Dec | `a6c1626` | Step 7: the agent asks the user to reflect on five questions and quotes the passages where the answer might be no: is each question answered once; what could be cut; are there too many numbers; could anyone understand the `Abstract`; does the `Discussion` come back to the `Introduction`. | The course feedback, turned into a check the agent runs before export. |
| 18 Dec | `e9bfa39` | Step 7: a sixth question, on points of tension: results that pull in different directions, a finding that disagrees with a source, a claim a limitation weakens, a conclusion stronger than its result. | Tensions were usually present but not stated. |
| 20 Dec | `874c7ce` | Two samples instead of one. The agent compares each step with both, and at step 7 compares the whole report with both on length, numbers per section, how the `Abstract` ends, and the link from `Discussion` to `Introduction`. | Students had used the deforestation report as their model, but it was only on a separate branch. |
| 20 Dec | `0d1bc4c` | The export check compares with the deforestation PDF; the development walkthrough is no longer part of the workspace. | The walkthrough was a development record, and the Word export was out of date. |
| 20 Dec | `cbad9b0` | New step 8, Review: the agent writes a short review of the finished report as an outside reader would give it. Export becomes step 9. | To give users the kind of feedback the course reviews gave, before they submit. |
| 21 Dec | `cada178` | Step 4: check the shape of the data before fitting a straight line, with the fitted line drawn on the figure; check that the data overlap enough to support an adjustment, for example with one panel per band of the adjustment variable; explain every equation in words. Step 8: the review checks the same. | Later reviews found slopes fitted to data that bend, adjustments resting on little overlap, and tests given only as formulas, including a correlation on a handful of group averages and a statistic built from means on heavy-tailed data. |
| 29 Dec | `84d2390` | Step 6: before any drafting, the user writes five or six sentences in their own words, as if emailing a colleague, and the abstract and conclusion are built from them; at most 150 words and three numbers in the abstract; at most two paragraphs of background before the question; every technical term explained in everyday words, with one name per thing. Step 5: the `Discussion` ends with one plain sentence per question and one on what we now know. Step 7: a cold-reader test, in which a fresh agent with no context reads each of the three sections alone and says what it found, what the question is, and what we now know. | See "Writing for a reader" below. |
| 30 Dec | `34bff94` | Step 8 rewritten after all 23 course reviews were finished: the checklist is for looking, and the review raises one labelled main point and at most two or three more, in about 250 to 350 words; points the reviewer has inferred are put as questions; points that rest on knowledge the reviewer can't check, or on numbers not computed, are left out or kept qualitative. New checks: the unit of replication, whether more data would be cheap, whether a difference was defined before testing, analyst choices that change the answer, one unit driving the result, measures built from each other, where the data came from, intervals that describe no real uncertainty, the most interesting result buried in a control or exception, a null framed by what it rules out, and a concrete replacement for each weak figure. Step 4 gains four rules: name the unit of replication, decide how large an effect matters, check whether a choice changes the answer, and prefer one model on all the data. | The same problems recurred across many reviews, and the reviewer's own edits to the drafts showed how a review should be written: shorter, one main point, questions rather than assertions where unsure, nothing the reviewer couldn't defend. |

### Writing for a reader

Abstracts, introductions and conclusions were often long and hard to follow, even when the analysis behind them was careful. Two observations from the reviews led to the changes of 29 December (`84d2390`):

- Several students wrote a clearer summary of their work in the email they sent with the report than in the report's own abstract. Written quickly, in their own words, to a person, it came out plain; drafted section by section with the agent, it came out dense.
- When the agent wrote a plain summary of a report for the reviewer, it was almost always easier to understand than the author's version, although the authors had used AI too. The agent had been asked to be thorough, and it was; it does not cut unless asked to.

So the plain version now comes first and comes from the user: the abstract and conclusion are built from their own five or six sentences, checked against the results but kept in their words. Firm limits make "concise" checkable rather than a matter of taste, and the cold-reader test checks whether the sections work without either the user or the agent having to judge their own writing. A plain summary still has to be checked against the report: in drafting the course reviews, the agent's own summaries sometimes claimed more than a report supported.

### What the reviewer's edits taught

Reading the final versions of the course reviews against the agent's drafts showed how the reviewer wanted a review to work, and these became rules (`34bff94`). The reviewer cut drafts by a third or more, and kept one clearly labelled main point. Inferences became questions ("Is the correlation calculated on the averages? If so…"). A point resting on subject knowledge the reviewer could not check was dropped, even when it seemed plausible, and a number the agent had suggested but not computed was kept qualitative. "I got a bit lost" stayed in, because it is useful to the author. The most valued suggestions were concrete: the figure that would show the result, the simpler test, the design for the next study.

### The review step

The new step asks the agent to write three to five paragraphs, addressed to the user, in this order:

1. What works, named concretely: the passage, figure or decision, and why it works.
2. The big picture: whether the `Abstract` says what we now know (and, if not, a draft of the sentence it should end with); whether the aim structures the questions; whether the analysis can tell us anything about the world.
3. The test and the figures: whether the natural test is used and named; whether each figure shows the result its question needs, in a shared style; whether a reader can say what one data point is.
4. The design: constraints that limit every result, stated where the results are.
5. Length and numbers: many versions of one result reduced to one, chosen with a reason.
6. The links: whether the `Discussion` returns to the `Introduction`, and whether the report is in the user's own voice.

It also asks the agent to be fair: quote rather than paraphrase, check every claim against the report, claim no more than the report supports, and say so when the analysis is sound and the comments are about presentation. These rules came from drafting the course reviews with the agent, where its first drafts sometimes overstated what a report said.

A review judges the report on its own terms, never against other reports (`772f99c`): no ranking and no relative praise or criticism. Drafting the course reviews showed how easily a sentence such as "the best link I have seen in these reports" slips in, and it tells the author nothing about their own report.

The agent produces the review and stops (`03f3c5a`). It ends by asking the user to read the review and make any changes themselves, and it neither edits the report nor offers to. Revising their own report after reading a review is the user's part of the work.

## Changes to the sample reports

| Date | Commit | Change |
| --- | --- | --- |
| 20 Dec | `3b079ed`, reverted in `0f24b38` | A heavy cut of the happiness sample, which also rewrote the `Abstract` and `Discussion`. Reverted, because it changed the meaning of text the author had written by hand. |
| 20 Dec | `4b63d39` | A gentle cut of the happiness sample instead: whole sentences only, `Abstract` and `Discussion` untouched. Removed defences of choices in `Methods`, a rank correlation, a joint p-value, and sentences repeated from `Methods` or a caption. From 3,492 to 3,158 words. |
| 20 Dec | `74b75f7`, `76aee7d` | The deforestation analysis moved from its own branch into `Sample Report/`, beside the happiness one. Re-run from its new place, all seven data outputs were byte-identical. The branch was then deleted. |
| 20 Dec | `7c68860` | A gentle cut of the deforestation sample: nine clauses carrying numbers removed from `Results`. From 3,202 to 3,122 words. |
| 20 Dec | `0185c72` | The happiness `Abstract` corrected from "about half" to "about two-fifths", matching `Results`. The walkthrough and the Word export removed. |

A lesson from the reverted cut: an agent asked to shorten a document will rewrite it unless told not to. Shortening by deleting whole sentences kept the author's meaning; rewriting changed it.

## Other changes

- `Submissions/` is ignored on every branch (`5bb501c` on `main`, `4e1070a` on `socio-dynamical-systems`), so student reports and reviews cannot be committed. A search of every commit on every branch found that none ever had been.
- Changes go one way, from `main` into the socioeconomic dynamical systems project, never back. That project received adapted versions of the step 4 and step 7 changes (`1b6d942`, `9a76692`). It does not yet have the review step.
