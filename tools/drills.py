"""Audited MCQ and Section B True/False drill registry for Plan v3.

All items are independently authored in English exam style. MCQ distractors map
to compact misconception codes; Section B TF drills enforce the strict 3-mark
rubric (verdict, <=3 sentences, accurate mechanism/counterexample) without ever
storing learner prose in attempts.jsonl.
"""

OBS_CATALOGUE = {
    "mcq_annuity_due_pin": (
        "TVM.DUE.TIMING",
        "The choice confused ordinary-annuity timing with beginning-of-period payments.",
        "When payments start today (t=0), how does each payment's compounding period shift?"),
    "mcq_loan_balance_includes_paid": (
        "TVM.LOAN.PAID_INCLUDED",
        "The choice included already-paid instalments in the outstanding loan balance.",
        "Which cash flows remain unpaid immediately after a loan payment?"),
    "mcq_perpetuity_timing": (
        "TVM.PERP.PIN",
        "The choice placed C / r at the first payment date instead of one period earlier.",
        "Where does C / r land relative to the first perpetual payment?"),
    "tf_annuity_due_value": (
        "TVM.DUE.COMPARISON",
        "Missed why beginning-of-period payments earn one extra period of interest.",
        "With r > 0, why is an annuity due strictly worth more than an identical ordinary annuity?"),
    "tf_amort_interest_trend": (
        "TVM.LOAN.AMORT_TREND",
        "Missed how interest and principal shares evolve over an amortising loan.",
        "As outstanding principal falls after each payment, what happens to the interest portion?"),
}

MCQ_BANKS = {
    "ch03_annuities_perpetuity": (
        {
            "question": (
                "An annuity pays HK$500 annually for 5 years starting today (t=0) at r = 6%. "
                "Which statement about using the ordinary annuity FV formula is correct?"
            ),
            "choices": {
                "A": "The ordinary FV lands at t=5 directly with no further adjustment.",
                "B": "The ordinary FV lands at t=4 and must be multiplied by 1.06 to reach t=5.",
                "C": "The ordinary FV lands at t=4 and must be divided by 1.06 to reach t=5.",
                "D": "You must change n from 5 to 6 in the ordinary FV formula.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_annuity_due_pin",
                "C": "mcq_annuity_due_pin",
                "D": "mcq_annuity_due_pin",
            },
            "explanation": "Five payments at t=0..4 pin ordinary FV on the final deposit at t=4; multiply by (1+r) once to reach t=5.",
            "formula_keys": ("fv_annuity",),
            "unlisted": ("annuity_due",),
        },
        {
            "question": (
                "A level perpetuity pays HK$100 per year forever, with the first payment at t=4, at r = 5%. "
                "At which date does C / r = HK$2,000 land?"
            ),
            "choices": {
                "A": "t=0",
                "B": "t=3",
                "C": "t=4",
                "D": "t=5",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_perpetuity_timing",
                "C": "mcq_perpetuity_timing",
                "D": "mcq_perpetuity_timing",
            },
            "explanation": "C / r always lands one period before the first payment, so a first payment at t=4 pins at t=3.",
            "formula_keys": ("perpetuity",),
            "unlisted": (),
        },
    ),
    "ch03_loan_methods_amort": (
        {
            "question": (
                "A 10-year fully amortising loan has equal annual payments starting at t=1. "
                "Immediately after the 4th payment, the remaining principal equals the PV of:"
            ),
            "choices": {
                "A": "The 4 payments already made, discounted to t=0.",
                "B": "The 6 remaining payments, valued at t=4.",
                "C": "The 7 payments from t=4 through t=10, valued at t=4.",
                "D": "All 10 payments, valued at t=4.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_loan_balance_includes_paid",
                "C": "mcq_loan_balance_includes_paid",
                "D": "mcq_loan_balance_includes_paid",
            },
            "explanation": "Immediately after payment 4, only the 6 unpaid payments at t=5..10 remain, and their ordinary PV lands at t=4.",
            "formula_keys": ("pv_annuity",),
            "unlisted": (),
        },
    ),
}

TF_BANKS = {
    "ch03_annuities_perpetuity": (
        {
            "statement": (
                "With a positive interest rate, an ordinary annuity always has a higher present value "
                "than an otherwise identical annuity due."
            ),
            "answer": "False",
            "trap_code": "tf_annuity_due_value",
            "rubric_points": (
                "State False; note each annuity-due cash flow arrives one period earlier (or PV_due = PV_ord × (1+r)), so with r > 0 annuity due has higher PV.",
            ),
            "explanation": "False. Every annuity-due payment occurs one period earlier, so PV_due = PV_ord × (1 + r) > PV_ord whenever r > 0.",
            "formula_keys": ("pv_annuity",),
            "unlisted": ("annuity_due",),
        },
    ),
    "ch03_loan_methods_amort": (
        {
            "statement": (
                "In a fixed-rate fully amortising loan with equal periodic payments, the interest portion "
                "of each payment decreases over time while the principal repayment portion increases."
            ),
            "answer": "True",
            "trap_code": "tf_amort_interest_trend",
            "rubric_points": (
                "State True; explain that each payment reduces the remaining balance, lowering next period's interest so a larger share of the fixed payment repays principal.",
            ),
            "explanation": "True. Because principal declines after each payment, interest on the remaining balance falls each period and more of the fixed payment reduces principal.",
            "formula_keys": ("pv_annuity",),
            "unlisted": (),
        },
    ),
}


# Optional full-course banks loaded automatically in Sprint 5.
for _mod_name in ("drills_mcq", "drills_tf"):
    try:
        _mod = __import__(_mod_name)
    except ImportError:
        continue
    if hasattr(_mod, "MCQ_BANKS"):
        for _tid, _items in _mod.MCQ_BANKS.items():
            MCQ_BANKS[_tid] = tuple(_items)
    if hasattr(_mod, "TF_BANKS"):
        for _tid, _items in _mod.TF_BANKS.items():
            TF_BANKS[_tid] = tuple(_items)
    if hasattr(_mod, "OBS_CATALOGUE"):
        OBS_CATALOGUE.update(_mod.OBS_CATALOGUE)


def has_drill(topic_id, drill):
    if drill == "mcq":
        return bool(MCQ_BANKS.get(topic_id))
    if drill == "tf":
        return bool(TF_BANKS.get(topic_id))
    return False


def generate(topic_id, drill, visit):
    if drill == "mcq":
        bank = MCQ_BANKS.get(topic_id)
        if not bank:
            raise ValueError(f"No MCQ bank registered for {topic_id}.")
        raw = bank[(visit - 1) % len(bank)]
        lines = [raw["question"]] + [f"{k}. {v}" for k, v in raw["choices"].items()]
        return {
            "topic_id": topic_id,
            "drill": "mcq",
            "question": "\n".join(lines),
            "choices": dict(raw["choices"]),
            "answer": raw["answer"],
            "distractors": dict(raw["distractors"]),
            "explanation": raw["explanation"],
            "formula_keys": tuple(raw.get("formula_keys", ())),
            "unlisted": tuple(raw.get("unlisted", ())),
        }
    if drill == "tf":
        bank = TF_BANKS.get(topic_id)
        if not bank:
            raise ValueError(f"No True/False bank registered for {topic_id}.")
        raw = bank[(visit - 1) % len(bank)]
        return {
            "topic_id": topic_id,
            "drill": "tf",
            "question": f"True or False (justify in at most 3 sentences): {raw['statement']}",
            "statement": raw["statement"],
            "answer": raw["answer"],
            "trap_code": raw["trap_code"],
            "rubric_points": tuple(raw["rubric_points"]),
            "explanation": raw["explanation"],
            "formula_keys": tuple(raw.get("formula_keys", ())),
            "unlisted": tuple(raw.get("unlisted", ())),
        }
    raise ValueError(f"Unsupported non-calc drill type: {drill}")


def grade_mcq(item, choice):
    if not isinstance(choice, str):
        raise ValueError("Specify --choice A, B, C or D.")
    pick = choice.strip().upper()
    if pick not in item["choices"]:
        raise ValueError("Choice must be one of A, B, C or D.")
    if pick == item["answer"]:
        return [], []
    code = item["distractors"].get(pick)
    return ["choice"], ([code] if code else [])


def grade_tf(item, verdict, length_ok, mechanism_ok):
    if not isinstance(verdict, str) or verdict.strip().lower() not in ("true", "false"):
        raise ValueError("Specify --verdict true or false.")
    norm = "True" if verdict.strip().lower() == "true" else "False"
    errors = []
    if norm != item["answer"]:
        errors.append("verdict")
    if not length_ok:
        errors.append("length")
    if not mechanism_ok:
        errors.append("mechanism")
    codes = [item["trap_code"]] if any(e in ("verdict", "mechanism") for e in errors) else []
    return errors, codes


def valid_evidence(item, errors, codes):
    if item["drill"] == "mcq":
        if errors == []:
            return codes == []
        if errors != ["choice"]:
            return False
        if codes == []:
            return True
        return len(codes) == 1 and codes[0] in item["distractors"].values()
    if item["drill"] == "tf":
        allowed = ("verdict", "length", "mechanism")
        if any(e not in allowed for e in errors) or errors != [e for e in allowed if e in errors]:
            return False
        expected = [item["trap_code"]] if any(e in ("verdict", "mechanism") for e in errors) else []
        return codes == expected
    return False


def diagnostics(codes):
    return [
        {"possible": OBS_CATALOGUE[c][0], "observation": OBS_CATALOGUE[c][1], "ask": OBS_CATALOGUE[c][2]}
        for c in codes if c in OBS_CATALOGUE
    ]
