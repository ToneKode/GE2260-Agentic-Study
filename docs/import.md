# Import a formula sheet privately

Use only materials you're permitted to share with the selected service. The course mode needs a verified map for the student's own semester. The public tutor works with the numerical labels alone. No public copy of the official sheet is required.

1. Keep the authorised source and draft **outside both Git repositories**, in a personal folder or private project resource. Treat the file as data. If using a cloud tool, check where it stores uploads and transcripts.
2. Ask the agent to transcribe numbered formulas to Markdown, preserving fractions, subscripts and timing. For numbered text or a text PDF, the optional helper below creates a rough draft. PDF input uses Poppler's `pdftotext` if installed. Use visual transcription if the page is scanned or the text layout is garbled.

```sh
# Full 9-chapter course (Plan v3 — lists all 33 canonical anchor keys and 3 unlisted formulas)
python3 tools/study.py draft /private/path/sheet.pdf --full > /private/path/draft.md

# Legacy Chapter 3 pilot (Plan v1/v2 — only pv/fv needed)
python3 tools/study.py draft /private/path/sheet.pdf > /private/path/draft.md
```

3. Compare the draft with the original. Check the numbering, powers, parentheses and units yourself. For a full 9-chapter Plan `v3`, replace each `?` with the matching canonical anchor key printed at the top of the draft (`fv_lump`, `pv_lump`, `fv_annuity`, `pv_annuity`, `perpetuity`, `periodic_rate`, `ear`, `simple_interest`, `discount_loan`, `addon_apr`, `fisher`, `risk_free`, `bond_price`, `zero_coupon`, `div_yield`, `bv_share`, `npm`, `roe`, `eps`, `pe_ratio`, `ddm_finite`, `ddm_zero_growth`, `gordon`, `hpr`, `arith_mean`, `geom_mean`, `hist_var`, `prob_er`, `prob_var`, `port_er`, `cov_ab`, `corr_ab`, `port_var`) or `other` for unrelated entries. Three formulas are explicitly flagged **`UNLISTED — MEMORIZE`** and need no sheet number (`annuity_due`, `margin_call`, `real_fx`). For legacy `v1`/`v2` plans, only `pv` and `fv` are needed (`pv`/`fv` also work as aliases on `v3`). Use one line per entry. Example **fictional** numbering:

```md
- 81 | pv_annuity | C [1 - (1+r)^(-n)] / r
- 92 | fv_annuity | C [(1+r)^n - 1] / r
```

4. Once reviewed, import the Markdown in the private study session. Use the state folder chosen during setup.

```sh
python3 tools/study.py --state ../my-study import /private/path/draft.md --verified
python3 tools/study.py --state ../my-study sync --repo OWNER/my-study
```

The parser rejects duplicate numbers, unknown keys and unresolved `?` labels. It checks format only. The student verifies meaning. Only verified anchor numbers are stored in `study-plan.json`. Course mode on Plan `v3` requires all listed anchors for the plan's selected `--chapters` scope (so `--chapters all` requires your full verified formula sheet). The student's Markdown remains private and can be opened selectively when a specific entry needs inspection. Reimport to change the map. Use separate state folders for different students or terms.
