# Representative Subagent Review

```text
created_at: 2026-07-11
scope: 001, 003, 006, 015, 025, 026, 039, 047
mode: subagent_review_only
files_changed_in_content: no
```

## 1. Review Setup

Three subagents reviewed the same eight representative units:

```text
Reader Agent: reader experience, narrative rhythm, AI-style residue
Technical Agent: PEP facts, current-spec boundaries, example/version risk
Form Agent: WeChat article vs book chapter differentiation
```

Reviewed units:

```text
001 How to read a PEP
003 PEP 20 / Pythonic
006 PEP 387 / backwards compatibility
015 PEP 634/635/636 / structural pattern matching
025 PEP 703 / optional GIL
026 PEP 484 / type hints
039 PEP 517/518 / build backend and pyproject.toml
047 Rejected PEP reading method
```

## 2. Overall Judgment

The final set is structurally usable, but the representative review found enough repeated patterns that revision should happen before publication.

Primary issues:

```text
Some WeChat articles still show template-like 作者按.
Some book chapters reuse generic 读完应能判断 items.
Some article/chapter pairs are too similar in order and explanation.
Some technical boundary notes need to be made more explicit.
Two technical issues are must-fix before publication.
```

No subagent recommended discarding the current content. The recommended direction is targeted revision, not regeneration.

## 3. Must Fix

### 015 book chapter

Issue:

```text
The book chapter metadata treats PEP 635 as Standards Track.
PEP 635 is Informational.
PEP 634 is Standards Track.
PEP 636 is Informational.
```

Action:

```text
Fix the 015 book chapter 资料卡.
Check whether any article text implies all three PEPs have the same Type.
```

Reference:

```text
https://peps.python.org/pep-0635/
```

### 026 article and book chapter

Issue:

```text
Some examples use modern Python typing syntax, such as list[T], collections.abc.Callable, and X | None.
These are valid modern Python, but they are not all original PEP 484-era syntax.
```

Action:

```text
Mark these examples as modern Python spelling.
Mention that list[T] comes from PEP 585 and X | Y comes from PEP 604.
Keep PEP 484 framed as the baseline that standardized type hints for Python 3.5.
```

References:

```text
https://peps.python.org/pep-0484/
https://peps.python.org/pep-0585/
https://peps.python.org/pep-0604/
```

## 4. High-Priority Should Fix

### 001

```text
Fix duplicate title-like opening in the WeChat article.
Add Provisional to the PEP status-reading discussion.
Clarify that Final PEPs are often historical design records, not always the current spec entry.
Narrow the WeChat article so it is not a compressed version of the whole book chapter.
```

### 003

```text
Rewrite 作者按 so it is PEP 20-specific.
Rewrite 读完应能判断 so it is about Pythonic judgment, not a generic PEP-reading checklist.
Reduce repeated negative framing such as "not a rulebook / not a scorecard / not a slogan".
```

### 006

```text
Rewrite 作者按 so it is PEP 387-specific.
Rewrite 读完应能判断 around compatibility decisions, deprecation, public API, and removal timing.
Update the deprecation-period explanation: current PEP 387 requires at least two years and at least two minor Python versions; five years is preferred unless an exception applies.
Make the 2025 update wording less brittle or add review-date context.
```

### 025

```text
Add a concrete free-threading mechanism or example, not only "complexity moves".
Clarify free-threaded build, GIL disabled at runtime, and automatic GIL re-enable for unsupported C extensions are different layers.
Avoid hard-coded review date in prose unless it is intentionally a publication-date note.
```

### 026

```text
Rework the middle so it is less like a tour of Any, TypeVar, Union, Callable, and stub files.
Return more often to PEP 484's design choices: gradual typing, static tooling first, no mandatory runtime gate, stubs as ecosystem protocol.
Move the Typing specification / current Python docs boundary earlier.
```

### 039

```text
Pull the WeChat article and book chapter further apart.
WeChat should focus on "how does pip know build requirements before build?".
Book should add frontend/backend boundary, hook failure modes, legacy fallback caveats, and backend choice criteria.
Clarify that missing build-backend fallback behavior depends on frontend and tool version.
```

### 047

```text
Avoid implying PEP 204 was about today's Python 3 range object.
Frame it as an early range-literal proposal in its historical context.
Add Provisional to the status-reading discussion.
Reduce PEP 0 abbreviation detail in the WeChat article; keep that detail in the book.
```

## 5. Units That Mostly Work

### 015

Strong parts:

```text
Opening from case x is effective and memorable.
The "shape, binding, restriction" model works for both article and chapter.
The book's 读完应能判断 is specific and useful.
```

Keep but consider:

```text
Add one not-for-match example in the book.
Shorten example-file wording in the article.
Add one sentence that __match_args__ is a library-author-facing matching interface.
```

### 025

Strong parts:

```text
"GIL was absorbing complexity" is the right entry point.
"No-GIL moves complexity rather than deleting it" is the right engineering judgment.
The article is still independently readable.
```

Keep but consider:

```text
Book chapter needs one extra layer about ecosystem migration, wheels, ABI, and test matrix.
```

### 047

Strong parts:

```text
"Rejected PEPs are design boundaries, not trash" fits the book's voice.
PEP 204 is a good concrete case.
The book's judgment checklist is unusually well matched to the topic.
```

Keep but consider:

```text
Add one more miniature rejected/superseded contrast if the article still feels too dependent on chapter 050.
```

## 6. Cross-Unit Patterns

### Pattern A: 作者按 template residue

Observed in:

```text
001, 003, 006
```

Rule:

```text
作者按 must name the unit's concrete reading problem.
Avoid reusable openings such as "这篇不把 PEP 当资料卡读".
```

### Pattern B: Generic book-ending checklist

Observed in:

```text
001, 003, 006
```

Rule:

```text
读完应能判断 must be chapter-specific.
For philosophy/process chapters, do not reuse syntax-PEP questions like "旧问题是什么" or "复杂度移到哪里".
```

### Pattern C: Article and chapter too close

Observed in:

```text
001, 006, 026, 039
```

Rule:

```text
WeChat uses a narrative path around one friction point.
Book uses a learning path with context, boundaries, examples, and reviewable structure.
Do not reuse the same section order across both forms unless the unit is inherently compact.
```

### Pattern D: Concept tour risk

Observed in:

```text
026, partly 039
```

Rule:

```text
Do not let chapters become a sequence of concept definitions.
Every important concept must answer why it appeared in this design.
```

### Pattern E: Current-spec boundary risk

Observed in:

```text
006, 015, 025, 026, 039, 047
```

Rule:

```text
When the topic has active current docs or living specs, say where the reader should check current behavior.
Avoid treating the PEP text as the final operational spec.
```

## 7. Differentiation Rules For Next Revision

```text
1. WeChat articles should keep one misunderstanding, one surprising example, or one engineering friction point.
2. Book chapters should add learning structure: context, concept boundary, examples, references, and judgment checklist.
3. Same unit, different order: WeChat follows narrative pressure; book follows learning order.
4. 作者按 must be custom-written for the PEP, not reusable across units.
5. 读完应能判断 must be custom-written for the PEP.
6. 资料卡 should appear where it helps the reader orient, not as a detached appendix.
7. WeChat reference material should be minimal; book references should say which source is historical and which is current.
8. Shared examples are acceptable, but article examples should create insight while book examples should train judgment.
```

## 8. Recommended Revision Order

### Pass 1: Technical must-fix

```text
015: fix PEP 635 metadata.
026: mark modern typing syntax and attribute PEP 585 / PEP 604.
047: correct PEP 204 historical framing.
025: clarify free-threaded build vs actual disabled-GIL runtime.
006: update PEP 387 deprecation-period wording.
```

### Pass 2: Template cleanup

```text
001, 003, 006: rewrite 作者按.
001, 003, 006: rewrite 读完应能判断.
Search the remaining 42 units for similar 作者按 and 读完应能判断 patterns.
```

### Pass 3: Medium-depth content revision

```text
025: add one concrete mechanism or ecosystem example.
026: reduce concept-tour structure and foreground gradual typing choices.
039: make book chapter more than formatted article by adding frontend/backend boundary and fallback caveats.
047: decide whether to add a second rejected-PEP miniature.
```

### Pass 4: Revalidation

```bash
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-07-11
```

If date-sensitive prose remains fixed at 2026-07-10, either update it during revision or keep validation pinned to that review date with a documented reason.

## 9. Source Notes

Official sources checked while consolidating the technical review:

```text
PEP 635: Type is Informational; Python-Version is 3.10.
PEP 484: Type is Standards Track; Python-Version is 3.5; static analysis is the primary goal.
PEP 387: deprecation period must last at least two years and warnings should appear in at least two minor Python versions; five years is preferred.
Python free-threading HOWTO: free-threaded builds start with Python 3.13; unsupported C extensions may re-enable the GIL; runtime GIL status can differ from build support.
```

Sources:

```text
https://peps.python.org/pep-0635/
https://peps.python.org/pep-0484/
https://peps.python.org/pep-0387/
https://docs.python.org/3/howto/free-threading-python.html
```
