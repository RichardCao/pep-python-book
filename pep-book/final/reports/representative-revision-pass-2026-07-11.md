# Representative Revision Pass

```text
created_at: 2026-07-11T03:59:58Z
scope: 001, 003, 006, 015, 025, 026, 039, 047, plus 046 date sync
mode: targeted_revision_after_subagent_review
status: revised_and_validated
```

## 1. Changed Files

```text
pep-book/final/articles/wechat/001-how-to-read-a-pep.txt
pep-book/final/book/chapters/01-how-to-read-a-pep.md
pep-book/final/articles/wechat/003-pep-20-pythonic.txt
pep-book/final/book/chapters/03-pep-20-pythonic.md
pep-book/final/articles/wechat/006-pep-387-backwards-compatibility.txt
pep-book/final/book/chapters/06-pep-387-backwards-compatibility.md
pep-book/final/book/chapters/15-pep-634-635-636-structural-pattern-matching.md
pep-book/final/articles/wechat/025-pep-703-optional-gil.txt
pep-book/final/book/chapters/25-pep-703-optional-gil.md
pep-book/final/articles/wechat/026-pep-484-type-hints.txt
pep-book/final/book/chapters/26-pep-484-type-hints.md
pep-book/final/articles/wechat/039-pep-517-518-build-backend-pyproject.txt
pep-book/final/book/chapters/39-pep-517-518-build-backend-pyproject.md
pep-book/final/articles/wechat/047-rejected-peps-how-to-read.txt
pep-book/final/book/chapters/47-rejected-peps-how-to-read.md
pep-book/final/articles/wechat/046-pep-602-annual-release-cycle.txt
pep-book/final/book/chapters/46-pep-602-annual-release-cycle.md
```

## 2. Main Fixes

```text
001: removed duplicate WeChat title line; added Provisional status; clarified current-spec boundary.
003: replaced template 作者按; rewrote book 读完应能判断 for PEP 20.
006: replaced template 作者按; updated PEP 387 deprecation-period wording; rewrote book judgment list.
015: fixed PEP 635 Type to Informational; added capture-pattern and sequence-pattern boundary notes.
025: clarified free-threaded build vs actual runtime GIL status vs C extension support.
026: marked modern typing syntax as post-PEP-484 spelling; added PEP 585 / PEP 604 boundary; added Python-Version 3.5.
039: added build-system example caveat; clarified frontend fallback depends on current tools/specs.
047: corrected PEP 204 historical framing around Python 2.0 range literals; added Provisional status.
046: updated review-date sentence after checking official PEP 602 page.
```

## 3. Validation

Command:

```bash
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-07-11
```

Result:

```text
Checked files: 100
Errors: 0
Warnings: 0
```

## 4. Source Checks

Official sources checked during this pass:

```text
PEP 1
PEP 204
PEP 387
PEP 602
PEP 635
PEP 484
Python free-threading HOWTO
```

## 5. Remaining Review Questions

The next deeper review should check:

```text
Whether the new boundary notes read naturally, not like pasted corrections.
Whether 001/003/006 now feel less template-driven.
Whether 026 still feels like a concept tour after adding modern-syntax caveats.
Whether 039 book chapter has enough extra value beyond the WeChat article.
Whether 025 added enough technical substance without becoming too current-doc heavy.
```
