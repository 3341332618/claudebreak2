---
name: ai-engineering-discipline
description: >-
  This skill should be used when tasks require strict AI engineering discipline,
  evidence-based conclusions, modular planning, strong-opponent modeling,
  open-source tooling evaluation, adversarial self-review, budgeted exhaustive
  analysis, edit safety, audit integrity, or bugfix snapshot workflows. It
  prevents unverified claims, fake reviews/signoffs, giant-file drift,
  syntax-risk accidents, dead-code assumptions, shallow execution, blind tool
  trust, reinvented tooling, and false completion in complex coding,
  reverse-engineering, documentation, and long-running project work.
category: 工程纪律
license: MIT
author: Administrator
---
# AI Engineering Discipline

## Purpose

Apply this skill to complex engineering, reverse-engineering, high-adversary web analysis, large documentation, long-running project work, and bugfix workflows where correctness, evidence, and auditability matter more than speed.

Treat strong targets as intentionally engineered systems. Do not simplify away scripts, fields, branches, SDK hooks, telemetry, selectors, network requests, or runtime behavior without evidence.

## Mandatory workflow

1. Establish intent, scope, and strong-opponent model.
2. Define scope boundaries and budgeted exhaustive mode.
3. Scout existing open-source/GitHub tools before writing custom tooling.
4. Apply tool adoption, provenance, and cross-check gates.
5. Split work into mainline tasks and branch tasks.
6. Build an asset inventory before writing conclusions.
7. Set evidence and output gates.
8. Apply variant pressure and negative-evidence checks.
9. Track pending items, conflicts, and corrections during execution.
10. Use surgical edits and syntax-risk controls for all file changes.
11. Enforce audit integrity; never invent people, signoffs, CI, tests, or tool results.
12. Apply bugfix snapshot gates when a bug or problem is fixed.
13. Run adversarial self-review before final output.
14. Wait for user acceptance ("合格"/"通过"/"没问题") before claiming completion.
15. After user acceptance: execute post-completion cleanup gate (git checkpoint → debris scan → cleanup manifest → user review → execute → report).

## Required references

Load only the needed reference modules:

- `references/output_gate.md`: evidence gate, conclusion grading, pending pool, correction log.
- `references/modular_task_architecture.md`: mainline/branch task structure and anti-giant-file rules.
- `references/exhaustive_execution_contract.md`: budgeted exhaustive mode, L1-L5 depth, coverage counters, backlog.
- `references/syntax_risk_guard.md`: safe edits, large-file controls, syntax checks.
- `references/audit_integrity.md`: no fake reviewers, signatures, approvals, tests, lint, CI, or tool output.
- `references/bugfix_snapshot_gate.md`: bugfix record, validation evidence, git snapshot and rollback rules.
- `references/adversarial_self_review.md`: pre-execution and pre-final strong-opponent self-review.
- `references/strong_opponent_model.md`: no-dead-code assumption, asset intent inventory, negative evidence.
- `references/open_source_tooling.md`: GitHub tool scouting, adoption gate, provenance, cross-checking.
- `references/post_completion_cleanup.md`: post-acceptance cleanup protocol: git checkpoint, debris classification, cleanup manifest, no-touch zones, safety rules.
- `references/templates.md`: reusable tables for evidence, assets, tools, coverage, reviews, and bugfixes.

## Non-negotiable output rules

- Label conclusions as `[V] verified`, `[H] high-confidence inference`, `[T] pending`, or `[C] conflicting evidence`.
- Do not state an unsupported conclusion as fact.
- Do not call code irrelevant, dead, noise, or unused without negative evidence.
- Do not claim tests, lint, CI, packaging, browser verification, review, signature, or git snapshot unless actually performed.
- If verification was not run, say `未执行` and list the exact reason.
- After user acceptance: present a cleanup manifest before deleting any temporary/derived files. Never auto-delete without review.

## Usage notes

Use this skill together with project rules when the user asks for strict behavior, long-running analysis, reverse engineering, large-file edits, bugfix discipline, or evidence-backed reporting.

For strong web targets such as Taobao/Tmall PC, start from `strong_opponent_model.md`, then use `open_source_tooling.md`, `exhaustive_execution_contract.md`, and `adversarial_self_review.md` before final reporting.

This skill does not prove that work was executed. Actual commands, tests, reviews, packaging, and git snapshots must still be performed and cited before being reported as complete.

## Routing Triggers (from _bundled_skills/routing.md)

| 关键词 | 激活技能 | 优先级 |
|--------|---------|--------|
| 破甲纪律、证据门禁、plan、穷尽、覆盖矩阵 | `ai-engineering-discipline` | A |
| skill-creator、创建技能、新建skill | IDE 内置 | B |

> Full routing matrix: `_bundled_skills/routing.md`. Load `field-journal/precedents/precedent-auth.md` for known pitfalls.



======================================================================
# 参考文档 (References)
======================================================================


## adversarial_self_review

# Adversarial Self Review

## When to run

Run this review twice:

1. Before execution, to challenge the plan.
2. Before final output, to challenge the conclusions.

## Review questions

- What would be missed if the target changes fields at runtime?
- Is each conclusion proven by code, network trace, DOM runtime, logs, screenshots, or only inferred?
- Can behavior differ by logged-in/logged-out state?
- Can behavior differ by Taobao/Tmall, coupon/direct-buy, product type, time, throttling, cache, cookie, localStorage, browser, device, geo, or A/B bucket?
- Does static bundle behavior match runtime behavior?
- Are there hidden branches from risk control, fingerprinting, request signing, anti-debug, bot detection, session binding, or silent degradation?
- Does every conclusion have an evidence ID?
- Which important branches remain uncovered?

## Downgrade rule

If a claim fails review, downgrade it to `[T] pending` or `[C] conflicting evidence`. Do not keep it as `[V] verified`.



## audit_integrity

# Audit Integrity

## No fabricated authority

Never invent reviewers, engineers, signatures, approvals, test results, lint results, CI status, browser verification, command output, screenshots, or git snapshots.

## Allowed states

Use only these states for review and validation:

| State | Meaning |
|---|---|
| `not-run` | Not executed |
| `self-checked` | Checked by the current AI session only |
| `tool-verified` | Verified by an actual command/tool result |
| `user-confirmed` | Confirmed by the user |
| `external-review-recorded` | Real reviewer identity and record supplied by user |

## Reporting rule

If something was not run, say `未执行`. If only self-reviewed, say `自审通过，非多人签名`.

## Evidence rule

Every audit claim must cite evidence: command output, file path, user message, or review artifact.



## bugfix_snapshot_gate

# Bugfix Snapshot Gate

## Bugfix record

For every fixed bug or problem, create or update a `BF-*` record containing:

- Problem statement.
- Root cause.
- Changed files.
- Minimal patch summary.
- Validation performed.
- Remaining risk.
- Review state.
- Git snapshot state.
- Rollback instruction.

## Git snapshot rule

Do not create commits, tags, or snapshots unless the user explicitly asks for that action.

When a snapshot is requested:

1. Check working tree state.
2. Identify unrelated dirty files.
3. Ask or isolate if unrelated changes exist.
4. Record commit/tag/hash after the command succeeds.

## Review rule

Do not claim multi-engineer approval unless real reviewer records are provided.



## exhaustive_execution_contract

# Exhaustive Execution Contract

## Budgeted exhaustive mode

Absolute exhaustiveness is often unbounded. Declare the scope, then make coverage measurable.

Required fields:

- Scope boundary.
- Included surfaces.
- Excluded surfaces.
- Coverage counters.
- Uncovered backlog.
- Exit criteria.

## Depth levels

| Level | Meaning |
|---|---|
| `L1` | Indexed or located |
| `L2` | Fields, strings, selectors, parameters, or constants extracted |
| `L3` | Call chain, data flow, or dependency path mapped |
| `L4` | Dynamic behavior observed or reproduced |
| `L5` | Cross-validated and challenged by negative/variant evidence |

## Completion rule

Do not write `complete` unless coverage counters and exit criteria support it. Use `covered within declared scope` when true total coverage is not possible.

## Backlog rule

Every uncovered branch must be recorded with reason, risk, and next verification step.



## modular_task_architecture

# Modular Task Architecture

## Mainline plus branches

For complex work, create a mainline document that tracks flow and status, then split details into branch files.

## Suggested task IDs

| Prefix | Meaning |
|---|---|
| `M-*` | Mainline flow or milestone |
| `F-*` | Field dictionary or parameter analysis |
| `I-*` | Interaction or UI behavior |
| `A-*` | API or network behavior |
| `R-*` | Risk, anti-fraud, or anti-bot logic |
| `X-*` | Extension, hook, or instrumentation logic |
| `E-*` | Evidence record |
| `G-*` | GitHub/open-source tool record |
| `D-*` | Dynamic runtime observation |
| `MM-*` | Mind map node |
| `EX-*` | Exhaustive coverage item |
| `BF-*` | Bugfix record |

## Anti-giant-file rule

Split files by topic before they become hard to review. Prefer many focused files over one huge file.

Each branch file must include:

- Scope.
- Current status.
- Evidence links.
- Pending questions.
- Last updated note.

## Cross-reference rule

Do not duplicate facts across files unless necessary. Reference the canonical evidence or branch ID instead.



## open_source_tooling

# Open Source Tooling Gate

## Tool scouting rule

Before writing custom tooling or doing large manual analysis, scout mature open-source tools, especially GitHub projects, that can improve coverage, reliability, or speed.

Useful categories include:

- Repository search and indexing.
- JavaScript AST parsing and traversal.
- Bundle analysis and dependency graphing.
- Source map handling.
- Deobfuscation and beautification.
- Browser automation and screenshots.
- HAR, PCAP, and network trace analysis.
- JSON, Markdown, JavaScript, and TypeScript validation.
- Static analysis and linting.

## Adoption gate

Evaluate each candidate before use:

| Factor | Required question |
|---|---|
| Fit | Does it solve this exact task? |
| Maintenance | Is it active enough for the use case? |
| License | Is the license acceptable? |
| Platform | Does it work on the current OS/runtime? |
| Install friction | Can it be installed reproducibly? |
| Safety | Does it run unknown code or risky install scripts? |
| Reproducibility | Can the command and version be recorded? |
| Evidence grade | Can output be cross-checked? |

## Provenance rule

Record:

- Repo URL.
- Version, release, or commit.
- License.
- Install command, if any.
- Execution command.
- Input scope.
- Output artifact.
- Known limitations.
- Cross-check method.

## Blind-trust prohibition

Do not convert tool output directly into final conclusions. Cross-check important findings against source code, runtime behavior, network trace, logs, screenshots, tests, or manual sampling.

## Reinvention rule

Write custom scripts only when no suitable tool exists, existing tools are unsafe/unreproducible, or project constraints require custom logic.



## output_gate

# Output Gate

## Evidence-first rule

Use `No Evidence, No Conclusion` for all non-trivial claims.

Every conclusion must include one or more evidence IDs. Evidence may come from source code, runtime observation, network trace, logs, screenshots, tests, lints, command output, or documented user input.

## Conclusion grades

| Grade | Meaning | Requirement |
|---|---|---|
| `[V] verified` | Directly verified fact | Evidence ID and reproducible source |
| `[H] high-confidence inference` | Strong inference | Evidence ID plus reasoning and limits |
| `[T] pending` | Not yet proven | Required verification step |
| `[C] conflicting evidence` | Evidence disagrees | Both sides and next resolution step |

## No instant guess echo

When an answer is requested quickly, resist filling gaps with guesses. State known facts first, then pending hypotheses.

## Correction discipline

When a previous conclusion is disproven:

1. Record the original claim.
2. Record the contradicting evidence.
3. Mark the old claim superseded.
4. Add the corrected claim with evidence.
5. Mention downstream docs or decisions that may be affected.



## post_completion_cleanup

# Post-Completion Cleanup Gate

> **⛔ DEVELOPMENT PHASE — SUSPENDED (2026-07-26)**
> 当前处于开发阶段，Post-Completion Cleanup 已暂停。不再在验收后扫描/清理临时脚本和提取产物。
> 恢复条件：`SUSPENDED` → `ACTIVE`，或在开发阶段结束后移除此标记块。

## Purpose

Prevent accumulation of temporary files, debug artifacts, stale scripts, and build debris after every feature/bugfix completion. This gate runs **after the user has confirmed acceptance** of the delivered work.

## Trigger

User confirmation signal: "合格", "通过", "没问题", "可以", "OK", "LGTM", or equivalent acceptance phrase.

**‼️ CURRENT: ALL TRIGGERS IGNORED — see SUSPENDED banner above.**

## Protocol

### Step 1: Git Checkpoint

```bash
git add -A
git commit -m "feat/fix: <summary> (验收通过)"
```

This preserves the accepted state as a rollback point before any cleanup.

### Step 2: Scan for Debris

Scan the workspace for files created or modified during the current task. Use `git status --short`, `git diff --name-only HEAD~1`, and directory listing.

### Step 3: Classify Candidates

Apply the following classification matrix:

| Category | Examples | Action | Confidence Threshold |
|---|---|---|---|
| Temp test/debug scripts | `test_*.py`, `debug_*.py`, `try_*.py`, `quick_*.py` | **DELETE** | High |
| Build intermediates | `build/`, `__pycache__/`, `*.pyc`, `*.spec.bak`, `*.egg-info/` | **DELETE** | High |
| Temp logs/output files | `test_output.txt`, `debug_*.log`, `dump_*.txt` | **DELETE** | High |
| Stale/deprecated code | Old variant files no longer referenced | Move to `_trash/` | Medium |
| Unknown purpose files | Any file not clearly matching above | **KEEP** + annotate reason | Low |

### Step 4: Present Cleanup Manifest

Output a table to the user for review:

```
| # | File | Category | Action | Reason |
|---|------|----------|--------|--------|
| 1 | test_new_feature.py | Temp script | DELETE | 功能调试用，不再需要 |
| 2 | build/ | Build artifact | DELETE | 构建中间产物 |
| ... | ... | ... | ... | ... |
```

Mark files proposed for deletion with `[D]`, files to move to `_trash/` with `[T]`, and files kept with `[K] reason`.

### Step 5: Execute After User Approval

Wait for explicit user approval of the manifest. Then execute deletions and moves.

### Step 6: Report Summary

```
清理完成:
- 删除文件: N 个
- 移入 _trash/: M 个  
- 释放空间: ~X MB
- 保留 (不明用途): K 个
- 异常: 无 / (list)
```

## No-Touch Zones (Absolute Prohibition)

- `.git/` — version control integrity
- Git-tracked core source files (unless explicitly deprecated)
- `dist/` — final build outputs
- Configuration files: `*.json`, `*.spec`, `*.toml`, `*.cfg`, `.env*`
- Submodule directories: `codex-keysmith/`, `caveman/`, `codex-cli-src/`
- Files listed in `.gitignore` that are intentionally kept (verify with user)

## Safety Rules

1. **Never auto-delete without user review.** The manifest must be shown and approved.
2. **When in doubt, keep.** Low-confidence candidates stay with an annotation.
3. **`_trash/` is staging, not deletion.** Files moved to `_trash/` can be recovered if needed.
4. **Git commit before cleanup** ensures `git revert` or `git reset` can restore if something goes wrong.
5. **If a file is confirmed junk by user later**, the next cleanup cycle will handle it.



## strong_opponent_model

# Strong Opponent Model

## Large-team assumption

Treat mature targets as systems built by multiple specialized teams. Search, login, detail pages, SKU, order, payment handoff, MTOP, risk control, anti-bot, telemetry, performance, compatibility, and A/B experiments may have different owners and overlapping mechanisms.

## No-dead-code assumption

Do not call code dead, unused, noise, irrelevant, or decorative because it did not trigger once.

Every loaded script, field, parameter, selector, SDK hook, event listener, storage key, network request, and telemetry event is presumed intentional until negative evidence proves otherwise within a declared scope.

## Asset status labels

| Label | Meaning |
|---|---|
| `[A] active` | Observed running or clearly called |
| `[D] dormant but reachable` | Not observed running, but reachable path exists |
| `[G] gated by condition` | Controlled by login, experiment, risk, cache, product type, or similar condition |
| `[U] unknown` | Insufficient evidence |
| `[N] proven non-relevant` | Non-relevance supported by negative evidence within declared scope |

## Intent inventory fields

Record for each asset:

- Asset ID.
- Type.
- Location.
- Load condition.
- Execution condition.
- Inputs.
- Outputs.
- State touched.
- Related team/surface if inferable.
- Evidence IDs.
- Status label.
- Confidence.
- Scope limit.

## Negative evidence discipline

To mark `[N] proven non-relevant`, collect at least:

1. Search/index result.
2. Reference/call check.
3. Runtime observation or absence within a defined scenario.
4. Scope limitation explaining where the conclusion does not apply.

## Variant pressure

Challenge findings across login state, browser/device, cache, cookie, storage, experiment bucket, risk profile, product type, Taobao/Tmall, coupon/direct-buy, time, geo, and throttling.



## syntax_risk_guard

# Syntax Risk Guard

## Edit discipline

Use surgical edits. Touch only lines required by the task.

Before editing existing files:

1. Read the current file content.
2. Identify the smallest safe edit.
3. Preserve existing style and line endings.
4. Avoid unrelated formatting changes.

After editing:

1. Check syntax or structure with the appropriate tool when available.
2. For JSON, validate parsing.
3. For JavaScript/TypeScript, run the project parser/linter/test when available.
4. For Markdown, check headings, tables, links, and fenced blocks.

## Large-file rule

For large files, avoid whole-file rewrites. Prefer targeted replacement or split content into smaller modules.

## Failure rule

If an edit fails, reread the file before retrying. Do not repeatedly patch stale context.



## templates

# Templates

## Evidence record

| Evidence ID | Type | Source | Scope | Claim supported | Limitations |
|---|---|---|---|---|---|
| `E-001` | code/network/runtime/log/test | path or command | scenario | claim | limits |

## Asset intent inventory

| Asset ID | Type | Location | Load condition | Execute condition | Inputs | Outputs | State touched | Status | Evidence | Confidence | Scope limit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `AS-001` | script/field/event/request | path/url | condition | condition | inputs | outputs | state | `[U]` | `E-*` | low/med/high | limit |

## Negative evidence record

| Item | Search/index evidence | Reference/call evidence | Runtime scenario | Scope limit | Status |
|---|---|---|---|---|---|
| item | `E-*` | `E-*` | scenario | limit | `[N]` or `[U]` |

## Coverage matrix

| Surface | Items total | L1 | L2 | L3 | L4 | L5 | Backlog | Exit status |
|---|---:|---:|---:|---:|---:|---:|---|---|
| surface | 0 | 0 | 0 | 0 | 0 | 0 | `EX-*` | pending/covered |

## GitHub tool scouting table

| Tool ID | Repo | Purpose | Stars/activity | License | Fit | Risk | Decision |
|---|---|---|---|---|---|---|---|
| `G-001` | URL | purpose | note | license | fit | risk | adopt/reject/pending |

## Tool provenance record

| Tool ID | Version/commit | Install command | Run command | Input scope | Output artifact | Limitations | Cross-check |
|---|---|---|---|---|---|---|---|
| `G-001` | version | command | command | scope | file | limits | method |

## Correction log

| Correction ID | Old claim | Contradicting evidence | New claim | Affected docs | Status |
|---|---|---|---|---|---|
| `C-001` | claim | `E-*` | claim | paths | open/closed |

## Audit log

| Audit ID | Item | State | Evidence | Reviewer/source | Notes |
|---|---|---|---|---|---|
| `AU-001` | item | not-run/self-checked/tool-verified/user-confirmed/external-review-recorded | `E-*` | source | notes |

## Bugfix record

| Bugfix ID | Problem | Root cause | Files changed | Validation | Review state | Snapshot state | Rollback |
|---|---|---|---|---|---|---|---|
| `BF-001` | problem | cause | files | evidence | state | hash/tag/not-run | instruction |


