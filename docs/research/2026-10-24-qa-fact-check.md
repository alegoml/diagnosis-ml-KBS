> Background research for the proposal presentation, written by an AI research agent
> (Claude Code) on 2026-10-24 at Alex's request. Every source and quote was checked
> against the original during the research, but the team has not reviewed this file
> yet: check a quote in the source before citing it. Context:
> `../journal/2026-10-24-alex-proposal-presentation.md`.

# Q&A fact check: MYCIN, chaining and certainty factors

Prepared 2026-10-24 for the Doctor ML proposal presentation. Every quote below was read in
a source I actually opened during this check (PDF text was extracted locally). Page numbers
are the printed book or journal page numbers unless marked "PDF p.". Anything I could not
open is marked **UNVERIFIED**.

Abbreviation: **B&S 1984** = B. G. Buchanan and E. H. Shortliffe (eds.), *Rule-Based Expert
Systems: The MYCIN Experiments of the Stanford Heuristic Programming Project*,
Addison-Wesley, 1984. Shortliffe's own site hosts it chapter by chapter (see Sources).
Chapter 11 of it reprints Shortliffe & Buchanan 1975, and Chapter 12 is a shortened version
of Adams 1976.

## Summary table

| # | Claim (short) | Verdict | Suggested wording | Source + location |
|---|---|---|---|---|
| 1 | MYCIN used backward chaining | **Correct, with a nuance** ("primarily") | "MYCIN mainly used backward chaining (goal-directed), with a few antecedent rules fired forward." | B&S 1984 Ch. 1, p. 5; Ch. 3, pp. 57, 60-61 |
| 2 | MYCIN could answer "why are you asking?" because of backward chaining | **Mostly correct** (it needed an explicit explanation module built on the goal tree) | "MYCIN's WHY command showed the goal and rule a question was for. This was natural because in backward chaining every question serves a goal the system is trying to prove." | B&S 1984 Ch. 18, pp. 345-346; Ch. 17, p. 333 |
| 3 | Forward = data-driven, every conclusion; backward = test a specific hypothesis | **Correct** (add: forward chaining can produce irrelevant conclusions) | "Forward chaining starts from the known facts and derives everything they support. Backward chaining starts from a hypothesis and looks for the facts needed to prove it." | Russell & Norvig, AIMA, Sec. 7.5, p. 231; B&S 1984 Ch. 1, p. 5 |
| 4 | Evidence against = negative CFs; MB, MD, CF = MB − MD | **Correct for the 1975 model**, partly outdated | "In the 1975 model, CF = MB − MD, ranging from −1 to +1. From about 1977, MYCIN/EMYCIN used a revised formula that softens mixed evidence." | B&S 1984 Ch. 11, pp. 248-249, 255; Ch. 10, pp. 215-216 |
| 5 | old + new × (1 − old) is from MYCIN, never > 1, order-independent | **Correct** for positive CFs (originally written for MB) | "This is MYCIN's combining function for positive evidence. It equals 1 − (1−a)(1−b), so it stays at or below 1 and the order of rules does not change the result." | B&S 1984 Ch. 11, pp. 254-255; Ch. 5, p. 114 |
| 6 | AND premise CF = min of condition CFs | **Correct** (MYCIN also treated CF ≤ 0.2 as false) | "As in MYCIN, the premise CF is the minimum of its conditions. MYCIN also treated conditions with CF ≤ 0.2 as false." | B&S 1984 Ch. 11, p. 255; Ch. 5, p. 98; Ch. 10, p. 211 |
| 7 | BN needs priors + conditional probabilities; CFs only a judgement per rule | **Partly correct** (true, but CFs hide assumptions) | "A Bayesian network needs a probability table for every variable given its parents. The CF model asks the expert for one number per rule, but it is only sound if the evidence is conditionally independent." | Heckerman, BN tutorial, Sec. 3, PDF p. 10; B&S 1984 Ch. 11, pp. 235, 237; Heckerman 1985, abstract |
| 8 | CFs are not a rigorous probability; who showed it? | **Correct**: Adams (1976) and Heckerman (1985/86), also Heckerman & Shortliffe (1992) | "Adams (1976) and Heckerman (1986) showed that CFs are only consistent with probability theory under strong assumptions, such as independent evidence." | Adams 1976 = B&S 1984 Ch. 12, pp. 264, 269-271; Heckerman 1985, arXiv PDF pp. 1, 4; Heckerman & Shortliffe 1992 abstract |
| 9 | An OR could be written as two rules with the same conclusion | **Correct as MYCIN practice, but not numerically equivalent** | "MYCIN wrote A OR B → C as two rules, A → C and B → C. Its authors warn this gives a different CF than one OR rule when both are true." | B&S 1984 Ch. 5, p. 81; Ch. 10, p. 212 |

## Details per claim

### 1. "MYCIN used backward chaining (goal-directed reasoning)."

**Verdict: correct, with a nuance.** The MYCIN book says "primarily". MYCIN also had a few
*antecedent rules* that fired in a data-driven (forward) way.

- B&S 1984, Ch. 1 "The Context of the MYCIN Experiments", p. 5: "MYCIN primarily uses
  backward chaining, or a goal-directed control strategy."
- B&S 1984, Ch. 3 "The Evolution of MYCIN's Rule Form", p. 57: "we chose a goal-directed
  control structure that allowed MYCIN to ask the relevant questions".
- Same chapter, p. 60: some rules were flagged "as antecedent rules to be invoked in a
  data-driven fashion rather than await goal-oriented invocation."

**Safe wording:** "MYCIN mainly used backward chaining. It started from a goal, such as
the identity of the organism, and asked the doctor only for the data it needed."

### 2. "MYCIN could naturally answer 'why are you asking this?' because of backward chaining."

**Verdict: mostly correct.** The WHY answers came from a *history tree* that mirrors the
goal-directed search, so the link to backward chaining is real. But the feature did not
come for free: Randall Davis built it explicitly (the TEIRESIAS work). Do not imply that
any backward chainer explains itself automatically.

- B&S 1984, Ch. 18 "Methods for Generating Explanations" (Scott, Clancey, Davis,
  Shortliffe), p. 345: the history tree "reflects MYCIN's goal-directed approach. Each node
  in the tree represents a goal".
- Same chapter, p. 346: "the system asks a question in order to find out about its current
  goal."
- B&S 1984, Ch. 17 "Explanation as a Topic of AI Research", p. 333: "Davis changed the
  RULE command to WHY and implemented a history tree".

**Risk for our presentation:** Doctor ML uses forward chaining and (as far as I know) does
not ask questions during inference, so it cannot answer "why are you asking?" in MYCIN's
sense. What it *can* do is answer "how did you reach this conclusion?" by keeping a trace
of the rules that fired. If the professor asks, say that.

**Suggested wording:** "MYCIN's WHY command showed which goal and rule a question served.
That fits backward chaining well, because every question is asked in order to prove a
current goal. Our forward-chaining system explains HOW a conclusion was reached instead,
using the trace of fired rules."

### 3. "Forward chaining is data-driven and suits finding every conclusion the evidence supports; backward chaining suits testing a specific hypothesis."

**Verdict: correct.** A useful addition: forward chaining can also derive conclusions that
nobody needs, which is why it has to be kept under control.

- Russell & Norvig, *Artificial Intelligence: A Modern Approach*, Sec. 7.5 "Propositional
  Theorem Proving", p. 231 (page sample on the official AIMA site; edition inferred to be
  the 4th from the page number): "Forward chaining is an example of the general concept of
  data-driven reasoning—that is, reasoning in which the focus of attention starts with the
  known data." It "can be used ... often without a specific query in mind." On the same
  page, humans "keep forward chaining under careful control, lest they be swamped with
  irrelevant consequences."
- B&S 1984, Ch. 1, p. 5: "In goal-directed reasoning a system starts with a statement of
  the goal to achieve and works 'backward' through inference rules".
- The AIMA sentence that is often quoted, "Backward chaining is a form of goal-directed
  reasoning. It is useful for answering specific questions ...", is on the next page, which
  I could not open: **UNVERIFIED** (quote it only after checking a physical copy).

### 4. "MYCIN handled evidence against a conclusion with negative certainty factors (MB, MD, CF = MB − MD)."

**Verdict: correct for the original 1975 model, but partly outdated.** Around 1977, van
Melle changed both the definition and the combining function for evidence with opposite
signs. The reason: with CF = MB − MD, one negative rule could cancel many positive rules.

- B&S 1984, Ch. 11 (= Shortliffe & Buchanan 1975), p. 248: "MB[h,e] = x means 'the measure
  of increased belief in the hypothesis h, based on the evidence e, is x'". MD is defined
  the same way for disbelief.
- p. 249: "CF[h,e] = MB[h,e] - MD[h,e]", with range "-1 ≤ CF[h,e] ≤ +1".
- p. 255: "Negative CF's indicate that there is more reason to disbelieve the hypothesis
  than to believe it."
- B&S 1984, Ch. 10 "Uncertainty and Evidential Support", pp. 215-216: "The only major
  change has been a redefinition of the combining function by Bill van Melle", because of
  "the potential for a single piece of negative evidence to overwhelm several pieces of
  positive evidence". The new definition is CF = (MB − MD) / (1 − min(MB, MD)), and two CFs
  of opposite sign combine as (X + Y) / (1 − min(|X|, |Y|)). It was "incorporated into all
  EMYCIN" systems from about 1977.

**Risk for our presentation:** Doctor ML uses CF in (0,1] only, so it cannot represent
evidence *against* a diagnosis. If asked, be honest: "MYCIN supported that with negative
CFs; our prototype does not yet."

### 5. "The combination formula old + new × (1 − old) for two positive CFs is from MYCIN, never exceeds 1, and does not depend on the order in which the rules fire."

**Verdict: correct.** Two precisions:

- **From MYCIN:** yes. In 1975 it was written for MB and MD (Combining Function 1). With
  positive evidence only, MD = 0, so CF = MB and the formula applies to CFs directly.
  B&S 1984, Ch. 11, p. 255: "MB[h,s1 & s2] = MB[h,s1] + MB[h,s2](1 - MB[h,s1])".
  B&S 1984, Ch. 5, p. 114, uses it directly on CFs: "Combining Function 1 gives
  Z = X + Y(1 - X)".
- **Never exceeds 1:** this follows from algebra. a + b(1 − a) = 1 − (1 − a)(1 − b). For a
  and b in (0,1], the product (1 − a)(1 − b) is ≥ 0, so the result is ≤ 1, and it equals 1
  only if a = 1 or b = 1. Adams uses the same factored form (B&S 1984, Ch. 12, p. 268,
  eq. 19).
- **Order-independent:** commutativity was an explicit design requirement. B&S 1984,
  Ch. 11, p. 254: "The order in which pieces of evidence are discovered should not affect
  the level of belief or disbelief in a hypothesis." The factored form is symmetric and
  associative, so any firing order gives the same number.
- **Caveat 1 (theory):** Heckerman showed that, if CFs are read with the *original
  probabilistic definition*, combining them would depend on the order. The formula itself
  is order-independent; the problem is that it does not match that definition (see
  claim 8).
- **Caveat 2 (implementation, my own reasoning, not from a source):** in a forward chainer,
  suppose a rule uses fact F before all the evidence for F has been combined. The
  downstream conclusion would then use an out-of-date CF for F, and the final result could
  depend on the firing order even though the formula is order-free. Test this case in the
  engine.

### 6. "Premise CF of an AND of conditions = minimum of the condition CFs."

**Verdict: correct.**

- B&S 1984, Ch. 11, p. 255, Combining Function 2: "MB[h1 & h2,e] = min(MB[h1,e],
  MB[h2,e])".
- B&S 1984, Ch. 5 "Details of the Consultation System", p. 98: SAND "maintains a record of
  the lowest value returned by any of its arguments. This number, termed TALLY".
- Same page: a condition returning "a number equal to .2 or less" is considered false. The
  0.2 threshold was "a heuristic for pruning", not part of CF theory (Ch. 10, p. 211).
- Conclusion CF = premise × rule CF is also MYCIN's: Ch. 5, p. 114: "X is the product of .7
  and TALLY (see Combining Function 4, Chapter 11)".
- Adams notes that min/max for AND/OR carry "Unstated ... strong restrictive assumptions"
  (B&S 1984, Ch. 12, p. 268). That is a fair criticism to mention if asked.

### 7. "A Bayesian network needs prior and conditional probabilities; certainty factors only need a judgement per rule."

**Verdict: partly correct.** Both halves are roughly true, but the contrast is too easy. A
CF per rule only behaves well under hidden assumptions, mainly conditionally independent
evidence, and Bayesian-network numbers can also come from experts rather than data. Also
note that Bayesian networks (1980s) came after MYCIN. The MYCIN authors compared CFs with
plain Bayes' theorem, not with Bayesian networks.

- Heckerman, "A Tutorial on Learning With Bayesian Networks" (arXiv:2002.00269), Sec. 3,
  PDF p. 10: a Bayesian network consists of "a network structure S that encodes a set of
  conditional independence assertions" and "a set P of local probability distributions
  associated with each variable."
- B&S 1984, Ch. 11, p. 235: programs using Bayes' theorem "require huge amounts of
  statistical data".
- Same chapter, p. 237: "we look for ways to handle decision rules as discrete packets of
  knowledge".
- Same chapter, p. 259: "we must insist that dependent pieces of evidence be grouped into
  single rather than multiple rules."
- Heckerman 1985 (arXiv:1304.3419), abstract: "all evidence which bears directly on a
  hypothesis must be conditionally independent on the hypothesis and its negation."

### 8. "A known limitation of certainty factors is that they are not a rigorous probability." Who showed it?

**Verdict: correct.** The main names are **J. Barclay Adams (1976)** and **David Heckerman
(1985 conference paper, 1986 book version)**. Heckerman & Shortliffe (1992) gave a later
synthesis. Shortliffe and Buchanan themselves accepted Adams's analysis.

- Adams 1976, reprinted as B&S 1984 Ch. 12, p. 264: "a substantial part of this model can
  be derived from and is equivalent to probability theory with the assumption of
  statistical independence."
- p. 269: CF = MB − MD is where "the MYCIN model departs from standard probability
  theory". A CF ranking can disagree with the probability ranking: "Because CF[h,e] does
  not correspond to the probability of h given e".
- p. 270: the MYCIN model "suffers from the same subtle restrictions on parameter
  estimation if it is to remain internally consistent." p. 271 adds that it works in MYCIN
  probably because "the chains of reasoning are short and the hypotheses simple".
- B&S 1984, Ch. 10, p. 214 (the MYCIN authors): "Adams correctly notes that there may be
  domains where the limitations of the CF model ... would seriously constrain" it.
- Heckerman 1985, arXiv PDF p. 4: "the original interpretation leads to the unappealing
  result that the belief in a hypothesis is dependent on the order in which evidence for
  the hypothesis is considered". Abstract (PDF p. 1): it "demonstrates that certainty
  factors must be elicited from experts in a precise fashion". Later in the same abstract:
  "assumptions implicit in the model are rarely true in practical applications."
- Heckerman & Shortliffe 1992, abstract (Microsoft Research page): they "delineate
  precisely its theoretical and practical limitations", and belief networks "overcome many
  of the limitations of the CF model."

**Citation note:** the 1986 book version of Heckerman's paper (Kanal & Lemmer (eds.),
*Uncertainty in Artificial Intelligence*, North-Holland) exists, but I did not open it, so
its page numbers are **UNVERIFIED**. Cite the UAI 1985 / arXiv version instead.

### 9. "In MYCIN, an OR between conditions could be written as two rules with the same conclusion."

**Verdict: correct as a description of MYCIN practice, but the two forms are not
numerically equivalent.** The MYCIN authors call this a known limitation.

- B&S 1984, Ch. 5, p. 81: "The premise of a rule is always a conjunction of one or more
  conditions. Disjunctions of conditions may be represented as multiple rules with
  identical action clauses."
- B&S 1984, Ch. 10, p. 212: "A V B V C → D was handled by defining three rules". With CFs
  below 1, all three rules can succeed and their evidence is accumulated. The result
  "might be very different from the CF that the expert would have given ... to the single
  disjunctive rule."
- **Worked example:** take rules A → C and B → C, each with CF 0.8, where A and B are both
  certain. The combination gives 0.8 + 0.8 × 0.2 = 0.96. A single (A OR B) → C rule with
  CF 0.8 and max for OR gives 0.8.

## Sources

1. E. H. Shortliffe and B. G. Buchanan, "A model of inexact reasoning in medicine",
   *Mathematical Biosciences* 23(3-4):351-379, 1975. doi:10.1016/0025-5564(75)90047-4
   (metadata checked on Crossref). Reprint read: B&S 1984 Ch. 11,
   https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-11.pdf
2. B. G. Buchanan and E. H. Shortliffe (eds.), *Rule-Based Expert Systems: The MYCIN
   Experiments of the Stanford Heuristic Programming Project*, Addison-Wesley, 1984.
   Chapters read (index: https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/):
   Ch. 1 (Chapter-01.pdf), Ch. 3 (Chapter-03.pdf), Ch. 5 (Chapter-05.pdf), Ch. 10
   (Chapter-10.pdf), Ch. 12 (Chapter-12.pdf), Ch. 17 (Chapter-17.pdf), Ch. 18
   (Chapter-18.pdf).
3. J. B. Adams, "A probability model of medical reasoning and the MYCIN model",
   *Mathematical Biosciences* 32:177-186, 1976. doi:10.1016/0025-5564(76)90064-X (metadata
   checked on Crossref). Read in its shortened reprint, B&S 1984 Ch. 12 "Probabilistic
   Reasoning and Certainty Factors".
4. D. Heckerman, "Probabilistic Interpretations for MYCIN's Certainty Factors", Proc. 1st
   Conf. on Uncertainty in Artificial Intelligence (UAI 1985), pp. 9-20 (from the arXiv
   report number). arXiv:1304.3419, https://arxiv.org/abs/1304.3419
5. D. Heckerman and E. H. Shortliffe, "From certainty factors to belief networks",
   *Artificial Intelligence in Medicine* 4(1):35-52, 1992.
   doi:10.1016/0933-3657(92)90036-O (Crossref). Only the abstract was read:
   https://www.microsoft.com/en-us/research/?p=321629
6. S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, Sec. 7.5,
   p. 231. The page sample was read at
   https://aima.eecs.berkeley.edu/~russell/aima/errata/aima-231.pdf. The edition is
   inferred to be the 4th (Pearson) and is **UNVERIFIED**; check it before citing.
7. D. Heckerman, "A Tutorial on Learning With Bayesian Networks" (1996, revised 2022),
   arXiv:2002.00269, https://arxiv.org/abs/2002.00269 , Sec. 3.
