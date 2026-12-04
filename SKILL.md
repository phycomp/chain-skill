---
name: chain-skill
description: >
  Use when reviewing, refactoring, or modularizing a set of skills into explicit
  parent-child chains: analyze usage scenarios, remove redundancy, build parent-child
  skill chains, hook lower-level skills only when needed, and close the loop with
  doc-layer + code-layer compliance. Triggers on "inspect skills", "chain skills",
  "refactor skills", "modularize skills", "parent-child chain", "skill audit",
  "skill loop", "閉環", "skill 閉環", or "skill 開發規格".
---

# Chain Skill — Refactor as a Closed Loop

Review a collection of skills and refactor it into a non-redundant, modular
hierarchy with clear parent-child relationships. The refactor itself must pass
the same closed loop it teaches.

## Core invariant (the loop)

Every skill change follows one loop. Do not skip a stage; do not add a stage
that has no trigger.

```
Usage scenario → Strict logic → Doc compliance → Code compliance
      ↑                                              │
      └──────── need-based hook + distill ←──────────┘
```

| Stage | Question it answers | Evidence |
|---|---|---|
| 1. Usage scenario | When is this invoked, and what problem is unique to it? | Inventory + scenarios |
| 2. Strict logic | Does every rule follow the invariant, with no stale/contradictory rule? | `rev-skill` Logic Consistency Check |
| 3. Doc compliance | Does the skill's own SKILL.md match current reality? | Read the doc, compare to code |
| 4. Code compliance | Does the actual demo/implementation obey the documented backend/widget/API? | Open the real `app.py` / code |
| 5. Need-based hook | Is a child skill actually required for this goal? | Goal predicate, not skill name |
| 6. Distill / close loop | Is the corrected rule recorded back into the source of truth? | Write into SKILL.md, re-audit |

The loop is closed only when stage 6 writes the correction back and re-runs the
audit. Reporting a problem without writing it back is an open loop.

### 唯一閉環方向契約（2026-11-30）

「唯一閉環」指**唯一一條治理主鏈**，不是「每條相鄰邊都要雙向引用」。本契約終止
「多分支更新鏈」與「全雙向」兩種誤讀：

| 角色 | 節點／方向 | 契约 |
|---|---|---|
| 唯一治理主鏈 | `skill-gvnor → rev-skill Gate 0–6 → chain-skill 六階段` | 唯一可寫入規則的路徑；`chain-skill ↔ rev-skill` 因共享 loop 而真雙向 |
| 生命週期 C/D 入口 | `skill-crud`（Create／Delete 全文；R/U 已 hook 出去） | C/D 由本技能持有；R/U 一律回 `skill-gvnor` 路由，不得另起更新分支 |
| 開發編排入口 | `dev-skill → skill-family／chain-skill／self-developed.list` | orchestrator，只 hook；不重述六階段規則；child 不反向另開入口 |
| 進化路由入口 | `evolv-router → evolv-skill／darwin-skill／chain-skill` | goal→hook 單向；child 被直接 description 命中時仍須回到本 router 宣告歸屬 |

- **單向 hook 是刻意設計，不是缺陷**：parent／router 不重複 child 規則，只做
  goal→hook；child 未在 SKILL.md 反向點名 parent 不構成斷鏈。避免 drift 的唯一
  方法是「規則只寫一次、其餘只引用」。
- **稽核判定**：`audit-skill-chain` 逐邊矩陣要標註方向（真雙向／單向／無引用／
  不適用），**不得以「每邊都雙向」做通過條件**；只有在共享 loop（`chain-skill
  ↔ rev-skill`）才要求真雙向。跨技能引用以字面行號為證據，語意引用但無字面名
  保守記「否」並於報告揭露。
- **唯一性檢查**：任何新增技能若宣稱治理／更新／進化「單一入口」，必須先與本表
  比對；重複持有 R/U／Gate／六階段全文即視為分支，須收斂為 hook。

## 1. Inventory

List the skills under review and capture for each:

- `name` and `description`
- Trigger conditions
- Core actions (what it does)
- Inputs/outputs
- Dependencies on other skills or tools

### Self-developed skills

> **唯一來源宣告：** `~/.config/skill-timer/self-developed.list`（由 `skill-timer` 擁有）是「哪些 skill 算自行開發」的 single source of truth。下表**僅供重構盤點索引**，不是判定依據。增刪 skill 時先改 allow-list，再同步下表。

Example inventory (self-developed skills):

| Skill | Triggers | Core actions | Lower-level hooks |
|---|---|---|---|
| `paperclip-router` | company-ops + marketing family parent / single entry (2026-11-24) | goal→hook to paperclip-* (task/governance/agent/deploy/launch) + market-*/marketing-* (plan/ideas/council/psychology/loops/relationships/channels/research) children; darwin E0-E3 evolution | `paperclip`, `paperclip-board`, `paperclip-converting-plans-to-tasks`, `paperclip-create-agent`, `paperclip-deploy-push`, `paperclip-launch`, `product-marketing`, `marketing-plan`, `marketing-ideas`, `marketing-council`, `marketing-psychology`, `marketing-loops`, `co-marketing`, `influencer-marketing`, `community-marketing`, `email-marketing`, `tiktok-marketing`, `reverse-engineer-marketing` (by goal); `video-market-analysis` (main parent `vid-router`, cross-ref only); `skill-family` (cross-family parent) |
| `paperclip-launch` | install/launch Paperclip | managed CLI, service, health, repairs | `repo-pull` (for env-profile); `paperclip-router` (parent) |
| `assign-maus` | deploy/assign OpenMausBot | create bots/channels, kickoff, assign tasks | `paperclip-launch` (if Paperclip needed) |
| `audit-skill` | external install／publish／re-review baseline（本機 develop 不 hook） | security scan, manifest, verdict | none |
| `distill-router` | distill/sediment family parent / single entry (2026-11-24) | goal→hook to `*-distill` + distill children; darwin E0-E3 evolution | `file-distill`, `topic-distill`, `sci-research-distill`, `sci-sediment`, `topic-viz`, `cangjie-skill`, `huashu-nuwa`, `impl-skill` (by goal); `skill-family` (cross-family parent) |
| `topic-router` | topic + Obsidian knowledge-base family parent / single entry (2026-11-24) | goal→route/refer to topic-* (topic-distill/viz main parent distill-router/viz-router, refer-only) + obsidian-* (automation/markdown/para-memory-files, direct hook); darwin E0-E3 evolution | `skill-seek` (original topic-seek, direct); `obsidian-automation`, `obsidian-markdown`, `para-memory-files` (direct, main parent); `topic-distill` (refer→`distill-router`), `topic-viz` (refer→`viz-router`), `topic-post`/`topic-workflow-auto` (deprecated, not hooked); `skill-family` (cross-family parent) |
| `toolkit-viz` | 蒸餾成果展示平台；本機 Streamlit 規則 SSOT 持有者 (2026-11-25 整合舊副本為單一來源) | 「蒸餾成果展示」「toolkit viz」「@toolkit-viz <topic>」→ Streamlit／靜態 HTML／Markdown 三輸出 + dashboard/search/upload/timeline；SSOT A–E 為唯一規則來源，他技能只引用不複製 | `quantum-website`（sync_topics.py／deploy by goal）；`chain-skill` + `rev-skill` (規則異動審查); `viz-router` (僅明確要求 mindmap 時) |
| `repo-pull` | clone/update repo | git clone/pull, install script | none |
| `rev-skill` | review/audit a skill, check rule logic | security alias → `audit-skill`; rename; top-to-bottom Logic Consistency Check | `audit-skill` (security gate) |
| `skill-crud` | 技能生命週期單一入口（C/R/U/D；R/U 已 hook `skill-gvnor`，2026-11-26） | Create／Delete 規則全文；Review／Update 改 goal→hook，消除與 `rev-skill`／`audit-skill` 的全文 drift | `skill-gvnor` (R/U 路由＋evidence bundle); `audit-skill` (安全證據); `rev-skill` (Gate 0–6); `chain-skill` (D 去重／索引同步); `task-changelog` (異動日誌) |
| `skill-gvnor` | 技能治理家族 parent / 單一入口（audit／inspect／revised／CRUD 四能力；2026-11-27） | goal→hook 到 `writing-skills`／`writing-plans`／`audit-skill`／`inspec-skill`／`rev-skill`／`chain-skill`／`skill-crud`／`using-superpowers`；統一七欄位 evidence bundle；不重複 child 規則全文 | `audit-skill` (安全證據); `rev-skill` (Gate 0–6); `skill-crud` (R/U 已 hook 本技能); `chain-skill` (去重／索引同步); `task-changelog` (異動日誌) |
| `dev-skill` | 技能開發編排 SOP：一次建立新技能＋parent-child 鏈＋治理同步 (2026-11-26) | D0–D6 編排：拆解→命名→建 parent→建鏈→allow-list／交叉索引同步→changelog→核對；orchestrator，不重述既有技能規則 | `skill-family`（建 parent）；`chain-skill`（建鏈／六階段）；`skill-timer` allow-list（SSOT）；`task-changelog`（異動日誌）；本機 develop 不 hook `audit-skill` |
| `refactor-skill` | review/refactor skill collection into modular hierarchy | parent-child chain, non-redundant modules, lower-level hooks | `chain-skill` (analysis); `audit-skill` (gate before publish) |
| `publish-to-github` | publish to GitHub | git init, create repo, push, release | `audit-skill` (before publish) |
| `push-router` | push/git family parent / single entry (2026-11-24) | goal→hook to push-*/\*-push/git-* children；進化 hook `darwin-skill` | `push-repo`, `quantum-website`, `push-env-profile`, `git-commit-and-push`, `ljg-push`, `publish-to-github`, `repo-pull`, `paperclip-deploy-push` (by goal); `skill-family` (cross-family parent)；`git-push` 已封存 |
| `quant-algo-auto` | DEPRECATED → quant-risk-bt + quant-channel (+ yt-vid)（已封存） | was strategy/backtest/risk/content; split-integrated 2026-11-24 | none |
| `quant-channel` | quant/finance channel topic planning | content pillars, 12-week content plan, SEO titles, KPIs | `quant-router` (parent); `yt-vid` (general video); `quant-risk-bt` (strategy accuracy) |
| `quant-router` | quant/investment family parent / single entry (2026-11-24) | goal→hook route to quant children; darwin E0-E3 evolution | `quant-channel`, `quant-risk-bt`, `quant-viz`, `stock-analysis`, `stock-market`, `crypto-report`, `dcf-valuation`, `financial-modeling`, `investment-memo` (by goal); `skill-family` (cross-family parent); `quant-algo-auto` (deprecated, not hooked) |
| `quantum-router` | quantum family parent / single entry (2026-11-24) | goal→hook route to quantum children; darwin E0-E3 evolution | `quantum-algo-qkd`, `quantum-pqc`, `ecc-crypto`, `qbit-arch`, `qbit-gate`, `qbit-viz`, `quixer-quantum-transformer`, `topological-insulator`, `generic-qcable` (by goal); `skill-family` (cross-family parent); `quantum-llm` (LLM-driven quantum/EM compute) |
| `llm-router` | LLM family parent / single entry (2026-11-26) | goal→hook to LLM children（backend／LLM-driven compute／agent／RAG／parser）; darwin E0-E3 evolution | `quantum-llm`, `ai-ml-app-engineering`, `llm-parser`, `agents`, `agents-sdk`, `qmd-skill` (by goal); `em-llm` (direct when goal = EM sim); `skill-family` (cross-family parent) |
| `quantum-llm` | LLM-driven quantum/EM compute parent (2026-11-26; chain `quantum-llm → em-llm`) | gate: 需求判別→backend→hook `em-llm`→見證；不重述 solver/CLI | `em-llm` (child; owns EM + LLM backend rules); `llm-router` (parent); `quantum-router` (cross-family) |
| `em-llm` | LLM-driven EM simulation tool-use pipeline | Ollama/OpenCode backend; Meep/SymPy/FDTD/FEM; RAG; KeplerAgent | `quantum-llm` (parent); `audit-worker-subagent` (verification discipline) |
| `vid-router` | video family parent / single entry (2026-11-24) | goal→hook route to vid-xxx/xxx-vid/video-*/video-autopilot/remotion-* children; darwin E0-E3 evolution | `video-autopilot`, `video-agent-producer`, `yt-vid`, `video-download`, `video-understand`, `video-edit`, `video-use`, `video-translate`, `video-market-analysis`, `video-script-storyboard`, `video-production-pipeline`, `video-toolkit`, `video_toolkit`, `video-agent-*`, `remotion-*` (by goal); `skill-family` (cross-family parent) |
| `viz-router` | visualize skill hierarchies / knowledge → SVG mindmap; viz family parent (2026-11-24, renamed from `viz-dboard`) | inventory, build hierarchy, render SVG | `chain-skill` (optional, post-refactor); viz children by goal (`mindmap-viz` / quant-viz / topic-viz master / hierar-viz) |
| `mindmap-viz` | draw mindmap SVG + validate (child; viz-router render step, 2026-11-24 抽離) | render SVG, XML parse validate | none (child; hooked by `viz-router`) |
| `skill-family` | closed-loop family router: 目標→hook 父節點; 六要求 + darwin S1-S6 進化 (2026-11-24) | parent route → hook children → existing-local → function set → distill | `viz-router` (draw), `social-router`, `push-repo`/`quantum-website`, `topic-distill`, `sci-sediment` (by goal), `txt-router` (txt 文件轉換家族, 2026-11-25) |
| `txt-router` | txt 文件轉換家族 parent / 單一入口 (2026-11-25, v1.1.0 擴充) | goal→hook to `txt-proc` (text→md→pptx、md→docx) + `pptx-manipulation` (既有 PPTX 編輯) + 10 個 skill-seek 整合特化 child; darwin E0-E3 evolution | `txt-proc`, `pptx-manipulation`（主要）＋ `ai-slides`/`dev-slides`/`html-slides`/`html-to-ppt`/`md-slides`/`md-to-office`/`ppt-visual`/`nature-paper2ppt`/`office-mcp`/`office-to-md` (by goal); `text2pptx-pipeline`/`txt-genoffice` (deprecated, not hooked); `skill-family` (cross-family parent) |
| `social-router` | social content loop | produce → publish → feedback orchestration | platform skills (by goal; `[MISSING]`/`[DEPRECATED]` marks kept 2026-11-24) |
| `sssn-seek` | OpenCode session 列舉／匯出 Markdown／跨 session 關鍵字檢索 | DB 唯讀 list/export/search | none (child; hooked by `sssn-router`) |
| `sssn-watch` | OpenCode session DB watermark 輪詢／變更報告 | watermark 偵測新訊息/關鍵字命中、JSON/MD 報告、排程情境 | none (child; hooked by `sssn-router`) |
| `sssn-router` | session family parent / single entry (2026-11-25) | goal→hook to sssn-seek/sssn-watch; darwin E0-E3 evolution | `sssn-seek`, `sssn-watch` (by goal); `skill-family` (cross-family parent) |
| `sci-router` | science family parent / single entry — goal→hook router only (v2.0.0, 2026-11-25) | 只做目標判別與下級 hook，不再持有 S1–S7 管線全文 | `topic-distill` + `arxiv-search` (topic→references/paper by goal); `sci-sediment` (Branch A 科學結果／概念驗證、Branch B 產品→商業計畫); `viz-router`/`topic-viz` (可視化); `quantum-website`/`ytauto`/`gws-drive-upload` (推送 by goal) |
| `sci-research-distill` | **DEPRECATED → `sci-sediment` Branch B** (merged 2026-11-25; thin alias kept for traceback) | ~~11-step artifact→market research~~ (now owned by `sci-sediment` v2.0.0) | none (retired; hook target = `sci-sediment`) |
| `sci-sediment` | science sediment child / merged target — v2.0.0 雙分支 (2026-11-25) | 共用核心 C1–C4（證據紀律唯一來源）+ Branch A 四區塊展示 + Branch B 11 步驟市場/商業計畫 | `sci-router` (parent); `topic-distill`/`heatload-coff-nist`/`viz-router` (by goal); 已合併 `sci-concept-valid` + `sci-research-distill` |
| `sci-concept-valid` | **DEPRECATED → `sci-sediment`** (merged 2026-11-24; 已封存, kept for traceback) | ~~evidence-bounded literature+calculation check~~ (now owned by `sci-sediment`) | none (retired; no hook target) |
| `file-organizer` | general file/folder organization | analyze, dedup, propose structure, cleanup | `file-distill` (when goal = topic sedimentation) |
| `file-distill` | evidence-based topic sedimentation | 6-phase classify with move log | none (child) |

### External (installed) skills

| Skill | Source | Role | Hooked by |
|---|---|---|---|
| `grill-me` | `vinvcn/mattpocock-skills-zh-cn` | 持續追問式計畫壓力測試（wrapper → `grilling`） | `assign-maus`（指派任務前可選） |
| `grilling` | `vinvcn/mattpocock-skills-zh-cn` | 實際執行 grill 流程 | `grill-me` |

## 2. Analyze usage scenarios

For each skill, answer:

- When does a user or agent reach for it?
- What problem does it solve that no other skill covers?
- Which skills are always used together?

Group skills that share triggers or are always co-invoked. A trigger that is
not resolvable by a later rule is a stale trigger — remove it or write the rule.

## 3. Remove redundancy

- Merge skills whose descriptions overlap and whose bodies duplicate guidance.
- Split skills that mix unrelated concerns (e.g., install + publish).
- Keep one source of truth for shared reference (e.g., GitHub publishing steps).
- If two skills teach the same rule, the child owns it and the parent hooks it —
  neither duplicates it.

## 4. Build parent-child chains

Design a hierarchy where:

- **Parent skills** orchestrate a workflow and delegate to children.
- **Child skills** are atomic, single-purpose capabilities.

Example chains:

```
paperclip-launch
  └── repo-pull          (pull env-profile before install)

publish-to-github
  └── audit-skill        (security gate before publish)

assign-maus
  └── paperclip-launch   (only if Paperclip must be running)

chain-skill
  └── rev-skill          (logic coherence; review goal only)
        └── viz-router    (route only → child 執行 SVG／demo 驗證)

sci-router (parent)
  ├── sci-research-distill   (child; only when goal = product concept → market/business plan)
  └── sci-sediment           (child; only when goal = evidence-bounded results sediment OR evidence-bounded concept/model verification — `sci-concept-valid` merged into it on 2026-11-24)

file-organizer
  └── file-distill       (only when goal = evidence-based topic sedimentation)

llm-router (parent / single entry)
  ├── quantum-llm        (child; LLM-driven quantum/EM compute gate)
  │     └── em-llm       (child; owns EM simulation + LLM backend rules)
  └── em-llm             (direct when goal = pure EM simulation, bypass gate)
```

## 5. Hook lower-level skills — only when needed

When a parent needs a child's capability, reference it explicitly:

- In prose: "Run the `audit-skill` skill before publishing."
- In a checklist: "Prerequisite: `repo-pull` completed."
- In code: invoke the child skill by name.

Do not duplicate the child's steps in the parent; hook instead.

### Need-based predicate

Hook by **workflow goal**, not by skill name:

- Goal is a **logic/compliance review** → hook `rev-skill`（Logic L6 文件↔實作一致）→ hook `viz-router`（僅 route 到 child 執行 SVG／demo 驗證；`viz-router` 不自行驗證）.
- Goal is **publishing/pushing** → hook `audit-skill` only; do **not** hook
  `viz-router` (no drawing or demo verification needed).
- User explicitly asks to "visualize / mindmap / show skill map" → hook
  `viz-router` for the mindmap.
- Within **sci-router (parent)** workflow: hook a child only by goal —
  - Goal is **product concept → market/business plan** → hook `sci-research-distill`.
  - Goal is **evidence-bounded concept/model verification or results sediment** → hook `sci-sediment` (with `sci-concept-valid` marked deprecated/merged).
  Do not duplicate children's steps in the parent; each child owns its rules.
- Goal is **evidence-based topic sedimentation** (classify a messy dir into subtopic folders with a move log) → hook `file-distill`; general tidy/dedup/structure-suggest stays in `file-organizer`.
- Two workflows sharing a schedule slot but holding different goals (e.g. skill-compliance check `[report-only]` vs personal-profile push `[publishes]`) → order them at the **systemd layer** (`Wants/After=` between services), not by hooking one skill body into another. Each service keeps its own invariant; the timer never publishes and the push service never audits.

A hook without a matching goal is a violation — it adds cost and blurs ownership.

### Optional visualization hook

After completing a refactor (Step 4), optionally invoke `viz-router` to render a mindmap of the resulting hierarchy:

- Trigger: user asks to "visualize", "mindmap", or "show skill map"
- Input: the parent-child chains defined in Step 4
- Output: SVG file (e.g., `skill-map.svg`)
- This is a **conditional hook** (dashed line in mindmap): only invoked on explicit request, not part of the core workflow.

## 6. Validate — close the loop

Run the stages in order; a later stage cannot replace an earlier one.

- **Scenario coverage** — every trigger in the inventory resolves to a rule.
- **Strict logic** — `rev-skill` Logic Consistency Check passes; no rule
  contradicts the invariant, no stale rule survives a behavior change.
- **Doc compliance** — the skill's own SKILL.md matches current reality. A
  stale "two demos" entry after the features were folded into one `app.py` is
  a doc-layer failure, even if the code is correct.
- **Code compliance** — open the actual code. A README line, a Demo-Tools
  table, or a `legacy` label does **not** make a violating implementation
  compliant. If code contradicts a rule, fix the code or remove the demo from
  the documented set — never paper over it with a nuance clause.
- **Need-based hook** — `chain-skill → rev-skill → viz-router` is used for a
  review goal; a publish/push workflow skips `viz-router`. Do not duplicate
  either check here — each is the single source of truth for its own layer.
- **Path invariant** — the canonical root is the traditional-character
  `~/薦家/布球/` (`薦`, not 荐). Any `~/荐家/` is a logic error: it creates a
  second empty tree and makes `cd A 2>/dev/null || cd B` pick the wrong one.
  Use the literal `~/薦家/...` and `test -d` first; never the fallback pattern.
- **Loop closure** — corrections are written into SKILL.md (not merely
  reported), then audit + drift verify are re-run. Record the date and change
  in the `Logic check:` line.

Before finalizing a refactor, hook `chain-skill → rev-skill` for the review
goal; `rev-skill` judges rule coherence (Logic L6 文件↔實作一致) and hooks
`viz-router` only to route to a child (e.g. `mindmap-viz` SVG validate) —
`viz-router` is route-only and does not verify by itself.

## Chinese conversion (merged from rev-skill)

When converting a skill into Traditional Chinese (繁體中文):

- Preserve code, commands, file paths, URLs, identifiers, and API names.
- Translate prose, headings, explanations, and comments.
- Keep trigger keywords (English and/or Chinese) for discoverability.
- Ensure `description` still starts with "Use when...".
- Validate frontmatter and relative links after editing.

## Common mistakes

- Merging skills that have different trigger conditions.
- Creating parent skills that just repeat child steps.
- Hooking a child that is not actually needed.
- Leaving orphaned skills with no clear owner.
- Changing the doc but not verifying the code (open loop).
- Using a `legacy` / `exception` label to excuse a rule violation.
- Using `~/荐家/` or a `cd A || cd B` fallback for canonical paths.

## Notes

- This skill is a reference process, not an automated refactor tool.
- Apply changes incrementally: refactor one chain at a time.
- Keep `audit-skill` as a gate before publishing or installing any EXTERNAL skill. 2026-11-26 裁決：開發本機技能（local develop）不需 hook `audit-skill`；本機 develop／update 走 `rev-skill` 直接呼叫 canonical script（僅在需要 report／manifest 時）。
- `rev-skill` owns the Logic Consistency Check (incl. Logic L6 文件↔實作一致);
  `viz-router` owns only the goal→hook decision — the hooked child owns the
  actual SVG／demo verification. This skill owns the loop and the goal-based
  hook decision.
- Logic check: 2026-11-22 — renamed from `inspect-skill`; frontmatter/description/title updated, all parent-child references rewritten, stray `EOF`/`echo` removed. Second pass: `rev-skill` inventory row corrected (alias + rename + logic check, not Chinese conversion); Step 6 now hooks the chain `chain-skill → rev-skill → viz-router` for doc/code compliance instead of duplicating them.
- Logic check: 2026-11-23 — rewritten as the **loop methodology** (user request: 「依照使用情境需求、嚴格邏輯、規則清楚、文件層合規、程式層合規、上下級鏈、分工明確、需要時才 hook、形成閉環、沉澱成 loop」). Added Core invariant loop table, need-based hook predicate, doc/code compliance stages, path invariant, and loop-closure requirement. Name kept as `chain-skill` per user decision; no new `loop-skill` created. RED evidence reused from prior observations (stale two-demo doc, raw matplotlib source misused, 荐家 path, unnecessary viz-router hook, doc-only fix).
- Logic check: 2026-11-23 (second pass) — declared `skill-timer`'s allow-list as the **single source of truth** for "self-developed"; the Inventory table is now explicitly **index-only**. Same declaration added to `skill-router`'s Available skills table so the three lists cannot drift silently. No refactor rules duplicated.
- Logic check: 2026-11-23 (social-router) — added the social content skill to allow-list first, then synced this index table and `skill-router`'s table. Index-only; allow-list remains authoritative. Renamed `social-loop` → `social-router` before first push.
- Logic check: 2026-11-23 (parent-child chains) — added two chains per user request: (1) `sci-concept-valid` as shared child hooked by both `sci-router` and `sci-research-distill`; (2) `file-distill` as child of `file-organizer`. Updated Inventory table, Example chains, and need-based predicate. Only chain-skill edited (sub-skills' existing references left as-is).
- Logic check: 2026-11-23 (research chain redesign) — user decided `sci-router` is the single parent with `sci-research-distill` and `sci-concept-valid` as children (replacing the earlier shared-child design). Inventory hooks, Example chains, and need-based predicate updated; file chain unchanged.
- Logic check: 2026-11-24 (family chain GREEN batch) — five-family refactor closed: (1) topic — R1 `topic-viz` replaced_by self-fix → `.opencode` master; R2 `topic-post` deprecation copy softened (uncertain, keep); R3 `topic-seek` → `skill-seek`; R4 `topic-distill` version 1.2.0; R5 `topic-distill-pipeline` deleted (backup /tmp/opencode/deprecation_backup/20261124-111016); R6 allow-list += `topic-distill`. (2) sci — S1 allow-list += `sci-router`; S2 merge `sci-concept-valid`→`sci-sediment` (deprecated_keep); S3 `sci-router` version 1.4.2 single Version Log; S4 redirect references; S7 no `scenario-router`. (3) social — SO1 parent（suite→child/index), SO2/SO3 marks, SO4 suite deprecated, SO5 no allow-list. (4) push — P1 allow-list += 3 push-*; P2 duplicate git-push sections → hook `push-repo`; P3 token-in-URL → GIT_ASKPASS mktemp; `push.sh` syntax OK. (5) viz — V1 family parent `viz-router`（原 viz-dboard）goal-based hook chain; V5 quant-viz description cleaned of embedded Logic check. Pre/post drift baseline: `~/skill-reports/manifests/green-pre.sha256`; GREEN edits on top, re-audit + drift verify pending.
- Logic check: 2026-11-25 (toolkit-viz 盤點同步) — allow-list (SSOT) 先補 `toolkit-viz`，再同步本表新增一列：蒸餾成果展示平台／Streamlit 規則 SSOT 持有者；hooks 為 `push-streamlit` (by goal)、`chain-skill` + `rev-skill` (規則異動)、`viz-router` (僅明確要求 mindmap)。背景：`~/軟體/代理人/.agents/skills/toolkit-viz/` 舊副本已刪除，規則集中至主版 SSOT；allow-list 仍為 self-developed 唯一來源，本表僅供索引。
- Logic check: 2026-11-26 (governance 裁決 — 開發本機技能不 hook audit-skill) — 依使用者更新規則：本機 develop 不需 hook `audit-skill`；與 `rev-skill` 既有「修改本機技能直接呼叫 canonical script、不需先載入安全閘技能」一致，延伸至「新建／開發」。同步 `audit-skill`（description／開頭／Mandatory Gate）、`chain-skill`（Notes／inventory `audit-skill` 行）、`skill-family`（index `audit-skill` 行）；外部 install／publish 強制閘門不變。
- Logic check: 2026-11-25 (skill-crud 盤點同步) — allow-list (SSOT) 先補 `skill-crud`，再同步本表新增一列：技能生命週期 C/R/U/D 合併全文（來源 skill-creator + writing-skills + writing-plans）。依使用者裁決採「獨立合併全文」而非 parent router，故本表標明其為合併真相來源；allow-list 仍為 self-developed 唯一來源，本表僅供索引。
- Logic check: 2026-11-25 (science family 合併) — `sci-research-distill` 11 步驟併入 `sci-sediment` v2.0.0 Branch B，本 skill 降為 deprecated_keep thin alias；`sci-sediment` 抽出共用核心 C1–C4 為證據紀律唯一來源、`sci-concept-valid` 維持已併入 Branch A；`sci-router` v2.0.0 收斂為純 goal→hook router，移除 S1–S7 全文。本表三列同步；allow-list 無增刪（`sci-router` 已在表內，`sci-sediment`／`sci-research-distill` 原不在 SSOT，属既有索引狀態，本輪不改）。
- Logic check: 2026-11-25 (push-streamlit 合併) — push-streamlit v1.3.1 的推送／部署規則完整併入 toolkit-viz D 節（repo 事實卡／sync 閘門／push-repo hook／push.sh／Cloud+HF+Kaggle／驗證／除錯），push-streamlit 降為 deprecated_keep thin alias（scripts/ 保留供 D 節引用）。本表 push-router／toolkit-viz／skill-family／sci-router 四列的 hook 標記同步改指向 toolkit-viz D；push-router／topic-post／viz-router／skill-family／skill-seek／skill-dependency-hook／social-media-suite／stock-market／sci-router／audit-credential／topic-distill／ai-ml-app-engineering 的引用亦同步。allow-list 保留 push-streamlit（比照 quant-algo-auto deprecated_keep 慣例）；歷史 deprecated 文件與 Logic check 原文不改。
- Logic check: 2026-11-25 (歸屬句修正) — 依稽核 `~/skill-reports/audit-skill-chain-vs-chain-skill.md` #6 發現，修正 `viz-router` 的 doc/code compliance 歸屬矛盾：`viz-router` 自述 route-only、不自行產出／驗證 SVG；改為「`rev-skill` 管 Logic L6 文件↔實作一致、hook `viz-router` → child 驗證」。同步 Example chains 標註、need-based predicate、loop closure 與 Notes。其餘 hook 規則未變；未新增 audit-skill-chain ↔ chain-skill hook（待裁決）。Gate 0 explicit consent（使用者「是改 chain-skill 的歸屬句」）；Gate 1 pre `chain-skill-attribution-pre.sha256`；Gate 2 RED 8/9；Gate 3 GREEN。
Logic check: 2026-11-26 (rev-skill / quantum-website 規則搬移) — 現行引用同步指向 `quantum-website`；僅引用同步，規則語意不變。Gate 0 explicit consent；Gate 1 `chain-skill-qw-move-pre.sha256`；Gate 2 RED `tests/test_quantum_website_rule_move.py`；Gate 3 GREEN；Gate 5 drift 僅預期檔。
Logic check: 2026-11-26 (dev-skill 沉澱) — 依使用者指令把上輪 `skill-family llm-router` + `chain-skill quantum-llm, em-llm` 流程沉澱為 `dev-skill` orchestrator（D0–D6：拆解→命名→建 parent→建鏈→allow-list／交叉索引同步→治理→changelog→核對）；`dev-skill` 只 hook 本 skill／`skill-family`／`skill-timer`／`task-changelog`，不重述六階段規則。allow-list SSOT 先補 `dev-skill`，再同步本表 inventory；本機 develop 不 hook `audit-skill` 一致。
Logic check: 2026-11-27 (skill-gvnor 索引同步) — allow-list SSOT 先補 `skill-gvnor`，再同步本表 inventory 兩列：`skill-crud` 的 R/U 改為 hook `skill-gvnor`（移除與 `rev-skill`／`audit-skill` 的全文重複）；新增 `skill-gvnor` 一列（audit／inspect／revised／CRUD goal→hook + 七欄位 evidence bundle）。依裁決別名指向未改（`inspect-skill`→`chain-skill`／`inspec-skill` 現行），僅文件化。Gate 0 explicit consent（使用者「繼續」＋上輪授權）；Gate 1 `chain-skill-gvnor-index-pre.sha256`（LOW SAFE，verdict APPROVE）；Gate 2 RED `tests/test_index_sync.py` 7 項（6 失敗、1 通過）；Gate 3 GREEN；Gate 5 drift verify。

Logic check: 2026-11-30 (唯一閉環方向契約) — 依稽核 `~/skill-reports/audit-skill-chain-governance-20261130.md` #2（16 邊僅 1 真雙向）與 #6（`skill-crud` 名實不符）裁決：於 Core invariant 後新增「唯一閉環方向契約」，把唯一閉環明確定義為唯一治理主鏈 `skill-gvnor → rev-skill Gate 0–6 → chain-skill`；宣告單向 hook 為刻意設計而非缺陷；稽核不得以「每邊雙向」做通過條件；定位四技能的入口角色。未改其子技能、allow-list 或既有規則全文，不新增分支。Gate 0 explicit consent（使用者「先改契約定義」）；Gate 1 `chain-skill-unique-loop-contract-pre.sha256`（LOW SAFE，verdict APPROVE）；Gate 2 RED `tests/test_unique_loop_contract.py` 6/6 失敗；Gate 3 GREEN；Gate 5 drift verify。
