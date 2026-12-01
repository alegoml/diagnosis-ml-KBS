> Background research written by AI research agents on 2026-12-01 at Alex's request
> (started with Claude Opus 5.5 via Antigravity, finished with Claude Code subagents).
> Check a quote in its source before citing it.

# Sources: expert-system foundations, evidence grading and evaluation

Part 2 of 3 of the Methodology research for Doctor ML. Builds on
`2026-10-24-qa-fact-check.md` (MYCIN CF facts, not repeated here) and
`../decisions/2026-12-01-certainty-factor-criterion.md`.

Conventions: "p." = printed page number; "PDF p." = page of the PDF file. Quotes are exact
substrings of text extracted locally from the source (only whitespace, hyphenation,
ligatures and curly quotes normalised; OCR slips are flagged where they occur). Where
only an abstract could be read, the text says so. **B&S 1984** = Buchanan & Shortliffe (eds.),
*Rule-Based Expert Systems*, Addison-Wesley, 1984.

## 1. Summary (references to cite in Methodology)

Numbers refer to Sec. 8. "Full" = full text read; "abstract" = only abstract and
metadata read.

| What Methodology must justify | Cite | Read |
|---|---|---|
| Rule-based expert system, knowledge separate from engine | [3] Davis & King (B&S Ch. 2) | full |
| Forward chaining = data-driven reasoning | [13] Russell & Norvig, AIMA 4th ed., Sec. 7.5.4 | 1 page + TOC |
| MYCIN was backward chaining; we keep its CF calculus but chain forward | [3] p. 49; [1] | full |
| CF model and MB definition (calibration formula) | [2] Shortliffe & Buchanan 1975 (B&S Ch. 11) | full |
| Experts' CFs were subjective; some CFs statistical; coarse CFs suffice | [1] Ch. 10 pp. 217-219 | full |
| Grading the source's evidence (A/B/C) | [10] Guyatt 2008 (GRADE), [11] Balshem 2011, [12] GRADE Handbook | abstract, abstract, full |
| A small discrete grade table is acceptable | [12] Sec. 5 ("continuum ... arbitrariness ... simplicity, transparency") | full |
| Trace of fired rules as explanation (HOW/WHY) | [5] Scott et al. (B&S Ch. 18); [1] Ch. 17 | full |
| Rules need their justification ("support knowledge") → our quote per rule | [6] Clancey 1983 (reprint B&S Ch. 29); [7] Swartout 1983 | full; abstract |
| Knowledge-acquisition bottleneck | [8] Feigenbaum 1977; [1] Ch. 7, Ch. 36 | full |
| Static verification of the rule base (anomalies) | [4] Suwa et al. (B&S Ch. 8); [14] Preece et al. 1992 | full; abstract |
| Test cases chosen by someone who did not write the rules; known answers | [9] Yu et al. 1979 (B&S Ch. 31); [1] Ch. 30 | full |
| Ablation-style experiment (perturb CFs, re-run same cases) | [1] Ch. 10 pp. 218-219 (Clancey & Cooper) | full |
| Future work: CFs learned/estimated from data | [2] p. 248; [16] Lacher et al. 1992 | full; abstract |

Optional: [15] O'Keefe & O'Leary 1993 (metadata only; cite only as a general V&V
survey), [17] Fu 1993 (abstract).

Key caveats for the paper: (a) MYCIN was goal-driven; our forward chaining is a design
change, not MYCIN's method. (b) GRADE grades clinical evidence and has no numbers; our
A/B/C-to-CF table is our own design, "inspired by" GRADE. (c) No verified classic
source uses the word "ablation"; present it as in the spirit of MYCIN's CF-sensitivity
study.

## 2. MYCIN's probabilistic definition of belief

Source read: B&S 1984 Ch. 11 (reprint of Shortliffe & Buchanan 1975), open PDF
`Chapter-11.pdf` (30 pages, printed pp. 233-262). Text extracted with `pdftotext`; the
formulas on p. 248 were garbled in the text layer, so **I rendered PDF p. 16 (= printed
p. 248) as an image and read the formulas from the page image**.

**2.1 The definition (B&S 1984 Ch. 11, pp. 247-248).**

- p. 247: "In accordance with subjective probability theory, it may be argued that the
  expert's personal probability P(h) reflects his or her belief in h at any given time.
  Thus 1 - P(h) can be viewed as an estimate of the expert's disbelief regarding the
  truth of h."
- p. 248 (MB, in words + ratio): "the proportionate decrease in disbelief is given by
  the following ratio: [P(h|e) − P(h)] / [1 − P(h)]. This ratio is called the measure of
  increased belief in h resulting from the observation of e, i.e., MB[h,e]."
- p. 248 (MD): "Suppose, on the other hand, that P(h|e) were less than P(h). [...] The
  proportionate decrease in belief in this case is given by the following ratio:
  [P(h) − P(h|e)] / P(h). We call this ratio the measure of increased disbelief in h
  resulting from the observation of e, i.e., MD[h,e]." (Ratios typed from the page image.)
- p. 248 (summary in words): "we consider the measure of increased belief, MB[h,e], to be
  the proportionate decrease in disbelief regarding the hypothesis h that results from the
  observation e. Similarly, the measure of increased disbelief, MD[h,e], is the
  proportionate decrease in belief regarding the hypothesis h that results from the
  observation e, where belief is estimated by P(h) at any given time and disbelief is
  estimated by 1 - P(h)."
- p. 248 (formal definition, "specified formally in terms of conditional and a priori
  probabilities"), transcribed from the page image:

  $$MB[h,e] = \begin{cases} 1 & \text{if } P(h)=1 \\ \dfrac{\max[P(h|e),P(h)] - P(h)}{\max[1,0] - P(h)} & \text{otherwise} \end{cases}$$

  $$MD[h,e] = \begin{cases} 1 & \text{if } P(h)=0 \\ \dfrac{\min[P(h|e),P(h)] - P(h)}{\min[1,0] - P(h)} & \text{otherwise} \end{cases}$$

  The authors add (p. 248): "Examination of these expressions will reveal that they are
  identical to the definitions introduced above. The formal definition is introduced,
  however, to demonstrate the symmetry between the two measures." Then p. 249:
  "CF[h,e] = MB[h,e] - MD[h,e]" (already in the Oct fact check).
- p. 248, independence: "when P(h|e) = P(h), the evidence is independent of the
  hypothesis (neither confirms nor disconfirms) and MB[h,e] = MD[h,e] = 0."

**Use for Doctor ML (calibration option):** for a rule "symptoms e → pitfall h", MB can be
estimated from a labelled case set as (P̂(h|e) − P̂(h)) / (1 − P̂(h)), where P̂(h) is the
base rate of the pitfall among cases and P̂(h|e) its rate among cases where the rule's
premise holds. That formula is MYCIN's p. 248 definition; applying it with frequencies is
our proposal, not something the chapter does.

**2.2 How MYCIN's experts actually assigned CFs (subjective, not from data).**

- B&S 1984 Ch. 11, p. 238, footnote 4: "The prompt used for acquiring the certainty
  measure from the expert is as follows: \"On a scale of 1 to 10, how much certainty do
  you affix to this conclusion?\"" Same footnote: "The English phrases are not given by
  the expert and then quantified; they are, in effect, \"canned-phrases\" used only for
  translating rules into English representations."
- p. 238 (main text): the expert, "When asked to weight his belief in this conclusion,
  he indicated a 70% belief that the conclusion was valid."
- p. 239: "the numbers he has given should not be construed as probabilities at all,
  that they are judgmental measures that reflect a level of belief."
- p. 237: "an expert may be able to offer an estimate of this number based on clinical
  experience and general knowledge, even when such numbers are not readily available
  otherwise."
- p. 237: "since the conditional probabilities reflect judgmental (and thus highly
  subjective) knowledge, a rigorous application of Bayes' Theorem will not necessarily
  produce accurate cumulative probabilities either."
- B&S 1984 Ch. 10 "Uncertainty and Evidential Support", p. 217: "The CF's in rules
  reflect two kinds of knowledge. In some cases, such as a rule that correlates the cause
  of meningitis with the age of the patient, the CF's are statistical and are derived
  from published studies on the incidence of disease. However, most CF's represent a
  mixture of probabilistic and cost/benefit reasoning."
  → Direct precedent for our two-tier view: a few CFs from data, most from judgement.

**2.3 MYCIN's CF sensitivity experiment (supports a coarse CF table and our ablation).**

- B&S 1984 Ch. 10, p. 218: "Analysis of MYCIN's reasoning networks suggests that the
  program should not be very sensitive to changes in rule CF's." Clancey and Cooper (1979)
  "undertook an experiment to determine quantitatively how sensitive MYCIN is to changes
  in rule CF's. The ten cases used in the formal evaluation of the meningitis rule set
  (see Chapter 31) were used for this study."
- p. 219: "rules were modified by mapping the existing rule CF's onto a new, coarser
  scale. [...] Trials were run using ten, five, four, three, and two intervals."
- p. 219: "Degradation of performance was only pronounced when the number of intervals
  was changed to three [...]. The fact that the organism list did not change radically
  indicates that MYCIN's rule set is not \"fine-tuned\" and does not need to be. The rules
  use CF's that can be modified by ± 0.2, showing that there are few deliberate (or
  necessary) interactions in the choice of CF's."
  → Precedent for (a) using a small table of CF values (our 3×3 grid) instead of
  fine-grained numbers, and (b) an ablation-style experiment that perturbs or removes the
  CFs and re-runs the same test cases. Caveat: one domain, ten cases, and p. 219 itself
  attributes the therapy stability partly to "a property of the domain".

**2.4 Spot-check of this section (second agent, 2026-12-01).** Re-downloaded
`Chapter-10.pdf` and `Chapter-11.pdf` and checked three quotes against the text layer
(whitespace-insensitive) and, for Ch. 10, against the rendered page images:

- Ch. 11, p. 239, "the numbers he has given should not be construed as probabilities at
  all, that they are judgmental measures that reflect a level of belief": **matches**
  (the text layer has a stray OCR quote mark, "level of\" belief"; the page is p. 239 by
  the running heads).
- Ch. 10, p. 218, "Analysis of MYCIN's reasoning networks suggests that the program
  should not be very sensitive to changes in rule CF's": **matches** (seen on the page
  image of PDF p. 11 = printed p. 218).
- Ch. 10, p. 219, "The rules use CF's that can be modified by ± 0.2, showing that there
  are few deliberate (or necessary) interactions in the choice of CF's": **matches** on
  the page image (PDF p. 12); the text layer renders "±" as "-+", so a plain text search
  will miss it.

No corrections were needed. Note: in `Chapter-10.pdf` PDF p. 1 is the "Part Four" title
page, so PDF p. n = printed p. 207 + n.

## 3. Evidence grading (GRADE, Oxford CEBM)

Why it matters: our CF table grades each rule's source (A data, B consensus/official
documentation, C single author). That idea comes from evidence grading in medicine. GRADE
is the standard reference; we borrow the *idea* (grade the body of evidence on an ordered
scale, start from the design and adjust), not its exact categories.

**3.1 Guyatt et al., BMJ 2008 (the requested paper).** Metadata checked on Crossref and
PubMed (PMID 18436948): title, the seven byline authors "on behalf of the GRADE Working
Group", *BMJ* 336(7650):924-926, published 26 Apr 2008, doi:10.1136/bmj.39489.470347.AD,
PMCID PMC2335261. **Only the abstract/standfirst could be read**: the full text is not
open access (PMC, Europe PMC and bmj.com all blocked automated access; NCBI efetch
returned front matter only). What I saw:

- Standfirst (PubMed/PMC): "Guidelines are inconsistent in how they rate the quality of
  evidence and the strength of recommendations. This article explores the advantages of
  the GRADE system, which is increasingly being adopted by organisations worldwide"
- PMC front matter: "This is the first in a series of five articles that explain the
  GRADE system for rating the quality of evidence and strength of recommendations."
- **Not verified:** the wording of the level definitions inside this article. Cite it only
  as "the GRADE system [ref]" and take definitions from 3.2/3.3 below.

**3.2 Balshem et al., J Clin Epidemiol 2011, "GRADE guidelines: 3. Rating the quality of
evidence"** (the GRADE series paper that defines the levels). Metadata: Crossref +
PubMed (PMID 21208779): *J. Clin. Epidemiol.* 64(4):401-406, Apr 2011,
doi:10.1016/j.jclinepi.2010.07.015. Read: **PubMed abstract only.** Quotes from it:

- "GRADE specifies four categories-high, moderate, low, and very low-that are applied to a
  body of evidence, not to individual studies."
- "In the context of recommendations, quality reflects our confidence that the effect
  estimates are adequate to support a particular recommendation."
- "Randomized trials begin as high-quality evidence, observational studies as low
  quality."
- "'Quality' as used in GRADE means more than risk of bias and so may also be compromised
  by imprecision, inconsistency, indirectness of study results, and publication bias. In
  addition, several factors can increase our confidence in an estimate of effect."

**3.3 GRADE Handbook (official, free full text).** H. Schünemann, J. Brożek, G. Guyatt,
A. Oxman (eds.), *GRADE Handbook for grading quality of evidence and strength of
recommendations*, "Updated October 2013",
https://gdt.gradepro.org/app/handbook/handbook.html (full HTML downloaded and read).

- Sec. 5, Table 5.1 "Quality of Evidence Grades": "High: We are very confident that the
  true effect lies close to that of the estimate of the effect." / "Moderate: We are
  moderately confident in the effect estimate: The true effect is likely to be close to
  the estimate of the effect, but there is a possibility that it is substantially
  different" / "Low: Our confidence in the effect estimate is limited: The true effect may
  be substantially different from the estimate of the effect." / "Very Low: We have very
  little confidence in the effect estimate: The true effect is likely to be substantially
  different from the estimate of effect" (labels and colons added by me; the table has
  them in two columns).
- Sec. 5, just after the table: "Quality of evidence is a continuum; any discrete
  categorisation involves some degree of arbitrariness. Nevertheless, advantages of
  simplicity, transparency, and vividness outweigh these limitations."
  → **Best single quote to justify our coarse A/B/C × specificity table.**
- Sec. 5.1: "The GRADE approach to rating the quality of evidence begins with the study
  design (trials or observational studies) and then addresses five reasons to possibly
  rate down the quality of evidence and three to possibly rate up the quality."
- Sec. 5.1.1: "randomized trials without important limitations provide high quality
  evidence" and "observational studies without special strengths or important
  limitations provide low quality evidence".
- Sec. 5.1 (after Tables 5.2-5.3): "GRADE is not a quantitative system for grading the
  quality of evidence."
- Sec. 5 (opening, before Table 5.1): "For guideline panels: The quality of evidence reflects the extent to
  which our confidence in an estimate of the effect is adequate to support a particular
  recommendation."

**Use for Doctor ML.** Our A ("shown with data"), B ("consensus or official
documentation"), C ("one author's reasoning") mirror GRADE's idea that the *type* of
evidence sets the starting confidence, and the handbook's "continuum ... arbitrariness ...
simplicity, transparency" sentence justifies a small discrete table. Honest differences to
state in the paper: GRADE grades a body of clinical evidence about an effect estimate, not
a rule; it has four levels, we have three; GRADE maps to no numbers ("not a quantitative
system"), while we map levels to CFs by our own design choice.

**3.4 Oxford CEBM Levels of Evidence: not verified.** The official page
(https://www.cebm.ox.ac.uk/resources/levels-of-evidence/ocebm-levels-of-evidence)
returned HTTP 403 to curl and to WebFetch. Do not cite without opening it in a browser.

## 4. Rule-based systems and forward chaining

**4.1 Russell & Norvig, AIMA, 4th (US) ed., Sec. 7.5.4 "Forward and backward chaining"
(pp. 230-232) and Sec. 9.3 "Forward Chaining" (p. 286).** Edition and page numbers checked
on the official book site (https://aima.cs.berkeley.edu/ says "Artificial Intelligence: A
Modern Approach, 4th US ed."; its full contents page https://aima.cs.berkeley.edu/contents.html
lists "7.5.4 Forward and backward chaining ... 230" and "9.3 Forward Chaining ... 286").
ISBN 978-0-13-461099-3 (Pearson; Open Library record: publish date "May 08, 2020", LC
class. "Q335 .R86 2021", 1136 pages). Text read: the official one-page sample
https://aima.eecs.berkeley.edu/~russell/aima/errata/aima-231.pdf (running head "Section
7.5 Propositional Theorem Proving 231"). **This resolves the Oct fact check's "edition
UNVERIFIED" caveat:** p. 231 lies inside Sec. 7.5.4 of the 4th ed. per the official
contents page. Quotes (p. 231):

- "Forward chaining is an example of the general concept of data-driven reasoning—that
  is, reasoning in which the focus of attention starts with the known data. It can be used
  within an agent to derive conclusions from incoming percepts, often without a specific
  query in mind."
- "humans keep forward chaining under careful control, lest they be swamped with
  irrelevant consequences."
- "The backward-chaining algorithm, as its name suggests, works backward from the query."
- Fig. 7.15 caption: "The forward-chaining algorithm for propositional logic." and "If a
  count reaches zero, all the premises of the implication are known, so its conclusion
  can be added to the queue."
- Caveat: AIMA's algorithm is for crisp (true/false) definite clauses; our CF handling is
  from MYCIN, not from AIMA. Cite AIMA for forward chaining only.

**4.2 Davis & King, "The Origin of Rule-Based Systems in AI", B&S 1984 Ch. 2
(pp. 20-52), open PDF `Chapter-02.pdf`.** Book metadata seen on the copyright page (`Contents.pdf`):
"ISBN 0-201-10172-6", "Reprinted with corrections, October 1984", Addison-Wesley.

- p. 24: production systems run "a select-execute loop in which one rule applicable to the
  current state of the data base is chosen and then executed. Its action results in a
  modified data base, and the select phase begins again." ... "this cycle is often
  referred to as a recognize-act, or situation-action, loop."
- p. 40: "Each rule is designed to be, ideally, an independent chunk of knowledge with its
  own statement of relevance (either the conditions of the LHS, as in data-driven system,
  or the action of the RHS, as in a goal-directed system)."
  → Supports "knowledge (rules in YAML) separate from the inference engine".
- p. 49: "A different approach to the selection process is used in the MYCIN system. The
  approach is goal-oriented and uses an RHS scan." and "because MYCIN is designed to work
  with judgmental knowledge in a domain where collecting all relevant data and
  considering all possibilities are very important, in general, it executes all rules
  from the conflict set rather than stopping after the first success."
  → **Important for the paper:** MYCIN was *backward* chaining (goal-driven). Doctor ML
  uses *forward* chaining with MYCIN's CF calculus; say so explicitly. MYCIN's "execute
  all rules, do not stop at the first success" matches our design (every applicable rule
  fires and its evidence is combined).
- p. 49 (footnote 15): "An AND/OR goal tree is a reasoning network in which AND's
  (conjunctions of LHS conditionals) and OR's (disjunctions of multiple rules that all
  allow the same goal/conclusion be reached) alternate."

Not used: Giarratano & Riley, *Expert Systems: Principles and Programming* (no text could
be read; see Sec. 9).

## 5. Explanation in expert systems and the knowledge-acquisition bottleneck

Page note: several open B&S PDFs start with a "PART" title page, so the PDF page is not
the chapter's first printed page. Printed pages below were taken from the running heads.

**5.1 MYCIN's explanation: B&S 1984 Ch. 17 "Explanation as a Topic of AI Research"
(pp. 331-337, `Chapter-17.pdf`) and Ch. 18, Scott, Clancey, Davis & Shortliffe, "Methods
for Generating Explanations" (pp. 338-362, `Chapter-18.pdf`).** Both read in full text.

- Ch. 17, p. 331: "an ability of the program to explain its reasoning and defend its
  advice was an early major performance goal."
- Ch. 17, p. 332, quoting Gorry (1973): "If experts are to use and improve the program
  directly, then it must be able to explain the reasons for its actions. Furthermore, this
  explanation must be in terms that the physician can understand. The steps in a
  deduction and the facts employed must be identified for the expert so that he can
  correct one or more of them if necessary."
- Ch. 17, p. 333: "Davis changed the RULE command to WHY" and "He also developed the HOW
  feature".
- Ch. 17, p. 333, footnote 2: "A survey of 200 physicians revealed that high-quality
  explanation capabilities were the most important requirement for an acceptable clinical
  consultation system." (the study is Ch. 34).
- Ch. 18, p. 341: "This general \"schema\" for how or why certain rules are used, together
  with a comprehensive record of the specific actions taken during a particular
  consultation, can be used as a basis for explaining the results of that consultation."
- Ch. 18, p. 345 ("The History Tree"): "Associated with each rule is a record of whether
  or not the rule succeeded, and if not, why it failed."
- Ch. 18, p. 349: "The explanation system was included in the system's original design in
  order to make the consultation program's decisions acceptable, justifiable, and
  instructive."
  → Precedent for Doctor ML's trace of fired rules (our equivalent of MYCIN's HOW).

**5.2 Clancey, "The epistemology of a rule-based expert system—a framework for
explanation", *Artificial Intelligence* 20(3):215-251, May 1983,
doi:10.1016/0004-3702(83)90008-5 (Crossref).** Read in its edited reprint, B&S 1984
Ch. 29 "Extensions to Rules for Explanation and Tutoring" (pp. 531-568,
`Chapter-29.pdf`), which says on p. 531: "This chapter is an edited version of an article
appearing in Artificial Intelligence 20:215-251 (1983)." Quote the reprint's pages, or
check the journal version before quoting it.

- p. 531: "GUIDON cannot justify the rules because MYCIN does not have an encoding of how
  the concepts in a rule fit together."
- p. 541: "it should be clear that the justifications of MYCIN's rules lie outside of the
  rule base. In other words, the record of inference steps that ties premise to action
  has been left out."
- p. 542: "MYCIN is a flat system of rules. It can only state its immediate reasoning
  steps and cannot explain them on any level of detail."
- p. 538, Fig. 29-5 caption: "Augmenting a knowledge source with three kinds of meta-level
  knowledge: knowledge for indexing, justifying, and invoking a MYCIN rule." (strategy,
  structure and support knowledge).
- p. 565: "the causal or mathematical models, statistical studies, or world knowledge that
  justifies the KS's is not used during reasoning."
  → **Justifies our `source.quote` / citation per rule:** we attach a small piece of
  "support knowledge" (where the rule comes from) to every rule, which plain MYCIN
  rules lacked. Honest limit: we store it for display; we do not reason with it.

**5.3 Swartout, "XPLAIN: a system for creating and explaining expert consulting
programs", *Artificial Intelligence* 21(3):285-325, Sep 1983,
doi:10.1016/S0004-3702(83)80014-9 (Crossref).** Read: **abstract only** (Semantic Scholar
API; full text paywalled).

- "Traditional methods for explaining programs provide explanations by converting the
  code of the program or traces of its execution to English. While such methods can
  sometimes adequately explain program behavior, they typically cannot provide
  justifications for that behavior."
- "The problem is that the knowledge required to provide these justifications was used to
  produce the program but is itself not recorded as part of the code, and hence is
  unavailable."
  → Same point as Clancey; use it in Limitations ("our trace explains *how*, the cited
  source gives a short *why*, but there is no deep causal model").

**5.4 Knowledge-acquisition bottleneck.**

- Feigenbaum, "The Art of Artificial Intelligence: Themes and Case Studies of Knowledge
  Engineering", *Proc. 5th IJCAI* (1977), pp. 1014-1028 (pages from the official IJCAI
  proceedings page https://www.ijcai.org/proceedings/1977/231 ; the PDF's last page,
  1029, holds the end of the references). Full PDF read:
  https://www.ijcai.org/Proceedings/77-2/Papers/092.pdf . p. 1020: META-DENDRAL "arose
  out of our DENDRAL work for two reasons: [...] second, by a recognition that the
  acquisition of domain knowledge was the bottleneck problem in the building of
  applications-oriented intelligent agents." Abstract (p. 1014): "The technical issues of
  acquiring this knowledge, representing it, and using it appropriately to construct and
  explain lines-of-reasoning, are important problems in the design of knowledge-based
  systems." (the PDF text layer garbles "appropriately"; read from the
  extracted text with that one word restored). Also p. 1014: "Everything PUFF knows about pulmonary function diagnosis is
  contained in (currently) 55 rules of the IF ... THEN ... form." (useful: a real
  diagnostic system of similar size to ours).
- B&S 1984 Ch. 7 "Knowledge Engineering", p. 149: "it was obvious to us that putting
  domain-specific knowledge into a program was a bottleneck in building knowledge-based
  systems (Buchanan et al., 1970)."
- B&S 1984 Ch. 36 "Major Lessons from This Work", p. 686: "Knowledge acquisition is now
  seen as the critical bottleneck in building expert systems." and the three stages:
  "1. knowledge base conceptualization (problem definition and choice of conceptual
  framework); 2. knowledge base construction (within the conceptual framework); and 3.
  knowledge base refinement".
  → For Doctor ML: our "expert" is the published literature, so acquisition = reading
  sources and extracting quotes; the CF table is our way of making that step reproducible.

## 6. Verification, validation and evaluation with test cases

**6.1 Verification vs. validation in the MYCIN book: Suwa, Scott & Shortliffe,
"Completeness and Consistency in a Rule-Based System", B&S 1984 Ch. 8 (pp. 159-170,
`Chapter-08.pdf`; based on *AI Magazine* 3:16-21, 1982, as stated on p. 159).** Full text
read.

- p. 159: "The process of verifying that a system is accurate and reliable has two
  distinct components: checking that the knowledge base is correct, and verifying that
  the program can interpret and apply this information correctly."
- p. 162, the anomalies a checker looks for: "Conflict: two rules succeed in the same
  situation but with conflicting results." / "Redundancy: two rules succeed in the same
  situation and have the same results." / "Subsumption: two rules have the same results,
  but one contains additional restrictions on the situations in which it will succeed."
  → Our loader's static checks (schema, CF matches the table, unknown facts) are a small
  version of the first component; the test cases are the second. **Redundancy matters
  more with CFs:** two redundant rules for the same conclusion are combined and inflate
  the CF (see the OR example in the Oct fact check, item 9), so it is worth checking.

**6.2 Preece, Shinghal & Batarekh, "Principles and practice in verifying rule-based
systems", *Knowledge Engineering Review* 7(2):115-141, Jun 1992,
doi:10.1017/S026988890000624X (Crossref).** Read: **abstract only** (reconstructed from
OpenAlex's abstract index; full text paywalled).

- "This paper surveys the verification of expert system knowledge bases by detecting
  anomalies. Such anomalies are highly indicative of errors in the knowledge base."
- "The first part describes four types of anomaly: redundancy, ambivalence, circularity,
  and deficiency."
  → Cite next to 6.1 when describing static checks of the rule base.

**6.3 O'Keefe & O'Leary, "Expert system verification and validation: a survey and
tutorial", *Artificial Intelligence Review* 7(1):3-42, Feb 1993,
doi:10.1007/BF00849196 (Crossref).** **Metadata only**: no abstract in Crossref, OpenAlex
or Semantic Scholar, and Springer blocked automated access twice. Safe to cite only as a
general survey of expert-system V&V; do not attribute any specific claim to it without
reading it (e.g. through the university library).

**6.4 MYCIN's evaluation methodology: B&S 1984 Ch. 30 "The Problem of Evaluation"
(pp. 571-588, `Chapter-30.pdf`) and Ch. 31, Yu et al., "An Evaluation of MYCIN's Advice"
(pp. 589-596, `Chapter-31.pdf`).** Full text read. Ch. 31 p. 589: "This chapter is an
edited version of an article originally appearing in Journal of the American Medical
Association 242:1279-1282 (1979)." (doi:10.1001/jama.1979.03300120033020 on Crossref; PubMed
PMID 480542 gives the full title "Antimicrobial selection by a computer. A blinded
evaluation by infectious diseases experts.", *JAMA* 242(12):1279-82, 21 Sep 1979, and
nine authors, Yu VL ... Cohen SN.) PubMed abstract: "Eight independent evaluators with
special expertise in the management of meningitis compared MYCIN's choice of
antimicrobials with the choices of nine human prescribers for ten test cases of
meningitis."

- **Cases chosen by someone outside the knowledge base (our "test cases written by a
  member who did not write those rules"):** Ch. 31, p. 590: "Ten patients with
  infectious meningitis were selected by a physician who was not acquainted with MYCIN's
  methods or with its knowledge base pertaining to meningitis."
- Blinding, Ch. 31, p. 590: "prominent infectious disease specialists, the evaluators,
  assessed these prescriptions without knowing the identity of the prescribers or knowing
  that one of them was a computer program." On the earlier bacteremia study (p. 590):
  its results "were difficult to interpret because of the potential bias in an unblinded
  study".
- Ch. 30, p. 572: the bacteremia study design "inherently assumed that the opinions of
  recognized experts provided the \"gold standard\" against which the program's
  performance should be assessed." and a criticism: "Questions were raised regarding the
  validity of a study in which the evaluators were drawn from the same environment in
  which the program was developed".
- Ch. 30, p. 579: "Evaluations require some kind of \"gold standard\"--a generally
  accepted correct answer with which the results of a new methodology can be compared."
  p. 580: two views of a gold standard: "(1) what eventually turns out to be the
  \"correct\" answer for a problem, and (2) what a human expert says is the correct
  answer when presented with the same information as is available to the program."
  → Our test cases are deliberately broken models, so their "correct answer" is known
  by construction (view 1), which is stronger than expert opinion. Say so.
- Ch. 30, p. 577, Table 30-1 step 3: "System refinement in which informal test cases are
  run to generate feedback from the expert and from users"; p. 577: "The third stage
  (Step 3) is as far as many systems ever get." → Honest placement of Doctor ML: a
  prototype with structured test cases (step 3-4), not a field-tested system.
- Ch. 30, p. 581 ("Biasing and Blinding"): "In designing any evaluative study,
  considerations of sources of bias are of course important."

**6.5 Ablation.** No classic expert-system source found that uses the word "ablation".
The closest verified precedent is MYCIN's CF-sensitivity experiment (Sec. 2.3: same ten
cases, rule CFs coarsened, outputs compared, B&S 1984 Ch. 10, pp. 218-219). Present our
ablation as "in the spirit of" that experiment. Cohen & Howe's AI-methodology papers are
a lead only (Sec. 9).

## 7. Calibrating certainty factors or rule weights from data

For the "option 2 / future work" paragraph of the CF decision record.

- **Statistical CFs existed in MYCIN itself:** B&S 1984 Ch. 10, p. 217 (Sec. 2.2 above):
  some "CF's are statistical and are derived from published studies on the incidence of
  disease". And the p. 248 MB definition (Sec. 2.1) gives the formula to estimate a rule
  CF from frequencies.
- **Probabilistic reading of CFs:** Heckerman (UAI 1985, arXiv:1304.3419) is already
  verified in `2026-10-24-qa-fact-check.md` (Source 4); not repeated here.
- **Learning CFs from data with gradient descent: Lacher, Hruska & Kuncicky,
  "Back-propagation learning in expert networks", *IEEE Trans. Neural Networks*
  3(1):62-72, 1992, doi:10.1109/72.105418 (Crossref).** Read: **abstract only**
  (reconstructed from OpenAlex's abstract index). Quotes:
  - "The authors develop back-propagation learning for acyclic, event-driven networks in
    general and derive a specific algorithm for learning in EMYCIN-derived expert
    networks."
  - "It offers automation of the knowledge acquisition task for certainty factors, often
    the most difficult part of knowledge extraction."
  - "Results of testing the learning algorithm with a medium-scale (97-node) expert
    network are presented."
  → Shows that tuning MYCIN-style CFs from labelled examples is an established idea. For
  Doctor ML, the simple frequency estimate of Sec. 2.1 is enough and easier to explain;
  cite Lacher et al. as the "learned weights" alternative in future work.
- **Revising a rule base with data (related, abstract only): Fu, "Knowledge-based
  connectionism for revising domain theories", *IEEE Trans. Systems, Man, and
  Cybernetics* 23(1):173-182, 1993, doi:10.1109/21.214775 (Crossref).** Abstract
  (OpenAlex): "a domain theory can be pushed onto the network, revised empirically over
  time, and decoded in symbolic form." Optional; only if the paper discusses hybrid
  symbolic/learned approaches.
- Caveat for the paper: any data-driven calibration needs labelled cases *kept apart
  from the evaluation cases*, otherwise the evaluation is optimistic (the CF decision
  record already says this).

## 8. Sources (IEEE style)

Format follows IEEE reference style; check against the template before pasting. "How
verified" says what was opened.

[1] B. G. Buchanan and E. H. Shortliffe, Eds., *Rule-Based Expert Systems: The MYCIN
Experiments of the Stanford Heuristic Programming Project*. Reading, MA, USA:
Addison-Wesley, 1984. ISBN 0-201-10172-6. — Verified: copyright page in the open
`Contents.pdf` (ISBN, "Reprinted with corrections, October 1984"); chapters read from
https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/ (this file: Chs. 2,
7, 8, 10, 11, 17, 18, 29, 30, 31, 36).

[2] E. H. Shortliffe and B. G. Buchanan, "A model of inexact reasoning in medicine,"
*Math. Biosci.*, vol. 23, no. 3-4, pp. 351-379, 1975, doi:10.1016/0025-5564(75)90047-4.
— Verified in the Oct fact check (Crossref); read as [1] Ch. 11.

[3] R. Davis and J. J. King, "The origin of rule-based systems in AI," in [1], ch. 2,
pp. 20-52. — Full text read (`Chapter-02.pdf`).

[4] M. Suwa, A. C. Scott, and E. H. Shortliffe, "Completeness and consistency in a
rule-based system," in [1], ch. 8, pp. 159-170. — Full text read (`Chapter-08.pdf`).
p. 159 says it is based on an article in *The AI Magazine* 3:16-21 (1982); that journal
version was not checked.

[5] A. C. Scott, W. J. Clancey, R. Davis, and E. H. Shortliffe, "Methods for generating
explanations," in [1], ch. 18, pp. 338-362. — Full text read (`Chapter-18.pdf`).

[6] W. J. Clancey, "The epistemology of a rule-based expert system—A framework for
explanation," *Artif. Intell.*, vol. 20, no. 3, pp. 215-251, May 1983,
doi:10.1016/0004-3702(83)90008-5. — Crossref metadata; text read in its edited reprint,
[1] ch. 29, pp. 531-568 (`Chapter-29.pdf`). Page numbers quoted in Sec. 5.2 are the
reprint's.

[7] W. R. Swartout, "XPLAIN: A system for creating and explaining expert consulting
programs," *Artif. Intell.*, vol. 21, no. 3, pp. 285-325, Sep. 1983,
doi:10.1016/S0004-3702(83)80014-9. — Crossref metadata; abstract only (Semantic Scholar
API).

[8] E. A. Feigenbaum, "The art of artificial intelligence: Themes and case studies of
knowledge engineering," in *Proc. 5th Int. Joint Conf. Artif. Intell. (IJCAI)*, 1977,
pp. 1014-1028. — Pages from https://www.ijcai.org/proceedings/1977/231 ; full PDF read
(https://www.ijcai.org/Proceedings/77-2/Papers/092.pdf).

[9] V. L. Yu, L. M. Fagan, S. M. Wraith, W. J. Clancey, A. C. Scott, J. Hannigan, R. L.
Blum, B. G. Buchanan, and S. N. Cohen, "Antimicrobial selection by a computer: A blinded
evaluation by infectious diseases experts," *JAMA*, vol. 242, no. 12, pp. 1279-1282,
1979, doi:10.1001/jama.1979.03300120033020. — Crossref + PubMed (PMID 480542) metadata
and abstract; text read in its edited reprint, [1] ch. 31 (`Chapter-31.pdf`).

[10] G. H. Guyatt, A. D. Oxman, G. E. Vist, R. Kunz, Y. Falck-Ytter, P. Alonso-Coello,
and H. J. Schünemann, "GRADE: An emerging consensus on rating quality of evidence and
strength of recommendations," *BMJ*, vol. 336, no. 7650, pp. 924-926, 2008,
doi:10.1136/bmj.39489.470347.AD. — Crossref + PubMed (PMID 18436948, PMCID PMC2335261);
standfirst only, full text not reachable.

[11] H. Balshem et al., "GRADE guidelines: 3. Rating the quality of evidence," *J. Clin.
Epidemiol.*, vol. 64, no. 4, pp. 401-406, 2011, doi:10.1016/j.jclinepi.2010.07.015. —
Crossref + PubMed (PMID 21208779) metadata and abstract.

[12] H. Schünemann, J. Brożek, G. Guyatt, and A. Oxman, Eds., *GRADE Handbook for
Grading Quality of Evidence and Strength of Recommendations*, updated Oct. 2013.
[Online]. Available: https://gdt.gradepro.org/app/handbook/handbook.html — Full HTML
read on 2026-12-01 (title and editors from the page itself).

[13] S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed.
Pearson, 2020/2021 (check the copyright page: Open Library gives publish date "May 08,
2020", the LC call number says "2021"). ISBN 978-0-13-461099-3. — Edition and section
pages from https://aima.cs.berkeley.edu/ and https://aima.cs.berkeley.edu/contents.html ;
text read: the official p. 231 sample.

[14] A. D. Preece, R. Shinghal, and A. Batarekh, "Principles and practice in verifying
rule-based systems," *Knowl. Eng. Rev.*, vol. 7, no. 2, pp. 115-141, Jun. 1992,
doi:10.1017/S026988890000624X. — Crossref metadata (authors Alun D. Preece, Rajjan
Shinghal, Aïda Batarekh); abstract via OpenAlex.

[15] R. M. O'Keefe and D. E. O'Leary, "Expert system verification and validation: A
survey and tutorial," *Artif. Intell. Rev.*, vol. 7, no. 1, pp. 3-42, Feb. 1993,
doi:10.1007/BF00849196. — Crossref metadata only.

[16] R. C. Lacher, S. I. Hruska, and D. C. Kuncicky, "Back-propagation learning in
expert networks," *IEEE Trans. Neural Netw.*, vol. 3, no. 1, pp. 62-72, 1992,
doi:10.1109/72.105418. — Crossref metadata; abstract via OpenAlex.

[17] L. M. Fu, "Knowledge-based connectionism for revising domain theories," *IEEE
Trans. Syst., Man, Cybern.*, vol. 23, no. 1, pp. 173-182, 1993, doi:10.1109/21.214775.
— Crossref metadata; abstract via OpenAlex.

Already verified elsewhere and not repeated: Adams 1976, Heckerman 1985/1986, Heckerman &
Shortliffe 1992 (`2026-10-24-qa-fact-check.md`, Sources 3-5).

## 9. Unverified / discarded

- **Guyatt et al. 2008, body text:** the four level definitions were *not* read in this
  paper (paywall/bot blocks at PMC, Europe PMC, bmj.com). Use [12] or [11] for the
  definitions; cite [10] only for "the GRADE system".
- **Oxford CEBM Levels of Evidence** (https://www.cebm.ox.ac.uk/resources/levels-of-evidence/ocebm-levels-of-evidence):
  HTTP 403 twice (curl and WebFetch). Not verified; GRADE is enough.
- **Giarratano & Riley, *Expert Systems: Principles and Programming*:** not opened (no
  text available); edition/ISBN not verified. Not needed: AIMA + Davis & King cover
  forward chaining.
- **Cohen & Howe, "How evaluation guides AI research", *AI Magazine* 9(4):35-43, 1988**
  (OpenAlex gives doi:10.1609/aimag.v9i4.952; Crossref did not resolve it) and **Cohen &
  Howe 1989, *IEEE Trans. SMC* 19(3):634-646, doi:10.1109/21.31069** (Crossref):
  possible general sources for AI evaluation methodology (ablation/lesion studies), but
  neither text nor abstract was read. **Unverified lead**; do not cite as is.
- **O'Keefe & O'Leary 1993 [15]:** metadata only (Springer blocked twice). Do not
  attribute specific claims to it.
- **Swartout 1983, Preece 1992, Lacher 1992, Fu 1993, Balshem 2011:** abstract only. The
  quotes above come from the abstracts; page numbers inside the papers are unknown.
- **Suwa et al. 1982 journal version** (*AI Magazine* 3:16-21): stated in [4] p. 159, not
  checked on Crossref.
- **AIMA 4th ed. year:** 2020 vs 2021 (see [13]); check the physical/ebook copyright page.
- **Discarded:** using AIMA as a source for certainty factors (Fig. 7.15 is crisp logic);
  claiming MYCIN used forward chaining (it did not, [3] p. 49).
