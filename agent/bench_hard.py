"""The bench's hard tier: longer, messier synthetic documents where the top free models stop scoring 100%.

By December 2026 two free models got every original task right, so the bench could no longer tell the best apart.
These tasks add what real files have: long tables, subtotal rows that must not be double-counted, mixed currencies
and units, OCR damage, a header repeated across a page break, restatements in footnotes, multi-quarter covenant
tests and letters with true and false claims mixed together.

Every document is generated here from a fixed seed, and every expected answer is computed by this code from the same
numbers, so no answer is typed by hand. tests/test_lab.py checks that data/bench/tasks.json matches this file.

    python -m agent.bench_hard      # rewrites the hard tasks in data/bench/tasks.json
"""
from __future__ import annotations

import json
import random
from datetime import date, timedelta
from pathlib import Path

TYPE = ("hard", "Hard cases")
SEED = 20261218


def _num(key: str, value: float, tol: float | None = None) -> dict:
    f = {"key": key, "kind": "number", "expect": value}
    if tol is not None:
        f["tol"] = tol
    return f


def _schema(fields: list[dict]) -> dict:
    kinds = {"number": {"type": "number"}, "text": {"type": "string"}, "bool": {"type": "boolean"},
             "set": {"type": "array", "items": {"type": "string"}}}
    return {"type": "object", "properties": {f["key"]: kinds[f["kind"]] for f in fields}, "required": [f["key"] for f in fields]}


def _task(id_: str, title: str, why: str, capability: str, instruction: str, document: str, fields: list[dict]) -> dict:
    return {"id": id_, "type": TYPE[0], "capability": capability, "title": title, "why": why, "instruction": instruction,
            "document": document, "schema": _schema(fields), "fields": fields}


# ---------------------------------------------------------------------------------------------- the tasks
def schedule_of_investments(rng: random.Random) -> dict:
    """40 holdings across three sectors with sector subtotal rows, some lines in EUR, values in thousands."""
    names = ["Alder", "Birch", "Cedar", "Dogwood", "Elm", "Fir", "Ginkgo", "Hazel", "Ironwood", "Juniper", "Kapok", "Larch",
             "Maple", "Nutmeg", "Oak", "Pine", "Quince", "Rowan", "Spruce", "Teak", "Umbrella", "Viburnum", "Walnut", "Yew",
             "Zelkova", "Acacia", "Banyan", "Cypress", "Ebony", "Hemlock", "Linden", "Magnolia", "Olive", "Poplar", "Redwood",
             "Sequoia", "Tamarind", "Willow", "Aspen", "Baobab"]
    suffix = ["Software", "Logistics", "Health", "Foods", "Energy", "Analytics", "Industrial", "Retail"]
    eurusd = 1.0850
    sectors = [("Technology", 14), ("Healthcare", 13), ("Industrials", 13)]
    lines, rows, i = [], [], 0
    lines.append("MERIDIAN GROWTH FUND III - SCHEDULE OF INVESTMENTS AS OF 30 SEPTEMBER 2026")
    lines.append(f"Fair values in thousands. Lines marked (EUR) are in EUR thousands; convert at EUR/USD {eurusd:.4f}.")
    lines.append("")
    for sector, n in sectors:
        lines.append(f"{sector}")
        sub_usd = 0.0
        for _ in range(n):
            name = f"{names[i]} {rng.choice(suffix)} {'Holdings' if i % 3 else 'Ltd'}"
            i += 1
            eur = rng.random() < 0.25
            fv = rng.randrange(1800, 48000) + rng.choice([0, 0.5])
            usd = fv * eurusd if eur else fv
            sub_usd += usd
            rows.append({"name": name, "usd": usd, "sector": sector})
            lines.append(f"  {name:<34} {fv:>12,.1f}{'  (EUR)' if eur else ''}")
        lines.append(f"  Subtotal {sector} (USD thousands, converted) {sub_usd:>12,.1f}")
        lines.append("")
    total = sum(r["usd"] for r in rows)
    lines.append(f"Total investments (USD thousands)              {'see note 4':>12}")
    biggest = max(rows, key=lambda r: r["usd"])
    over25 = sum(1 for r in rows if r["usd"] > 25000)
    hc = sum(r["usd"] for r in rows if r["sector"] == "Healthcare")
    fields = [_num("total_fair_value_usd_k", round(total, 1), tol=max(1.0, total * 0.0005)),
              {"key": "largest_holding", "kind": "text", "expect": biggest["name"]},
              _num("holdings_over_25m_usd", over25),
              _num("healthcare_share_pct", round(100 * hc / total, 1), tol=0.15)]
    return _task("hard-schedule-of-investments", "Schedule of investments: 40 lines, subtotals, two currencies",
                 "Long holdings tables where subtotal rows must not be counted twice and some lines need FX conversion.",
                 "data_qa",
                 "From the schedule: total_fair_value_usd_k = the total fair value of all 40 holdings in USD thousands "
                 "(convert EUR lines; do not add the subtotal rows). largest_holding = the name of the largest holding by "
                 "USD value. holdings_over_10m_usd = how many holdings are worth more than USD 10,000 thousand. "
                 "healthcare_share_pct = Healthcare's share of the total, as a percentage with one decimal.",
                 "\n".join(lines), fields)


def restated_income_statement(rng: random.Random) -> dict:
    rev = [rng.randrange(180000, 220000), 0]
    rev[1] = round(rev[0] * rng.uniform(1.06, 1.14))
    cogs = [round(rev[0] * 0.58), round(rev[1] * 0.57)]
    sga = [round(rev[0] * 0.17), round(rev[1] * 0.165)]
    rnd = [round(rev[0] * 0.06), round(rev[1] * 0.062)]
    restate = rng.randrange(2100, 3900)  # 2025 SG&A restated upward (a lease reclassification)
    op = [rev[0] - cogs[0] - sga[0] - rnd[0], rev[1] - cogs[1] - sga[1] - rnd[1]]
    op_restated_2025 = op[0] - restate
    growth = 100 * (op[1] - op_restated_2025) / op_restated_2025
    doc = "\n".join([
        "HARBORLINE INSTRUMENTS INC. - CONSOLIDATED STATEMENT OF OPERATIONS (USD thousands)",
        "                                   FY2026        FY2025 (as previously reported)",
        f"Revenue                         {rev[1]:>10,}      {rev[0]:>10,}",
        f"Cost of revenue                 ({cogs[1]:>9,})     ({cogs[0]:>9,})",
        f"Gross profit                    {rev[1] - cogs[1]:>10,}      {rev[0] - cogs[0]:>10,}",
        f"Selling, general and admin.     ({sga[1]:>9,})     ({sga[0]:>9,})",
        f"Research and development        ({rnd[1]:>9,})     ({rnd[0]:>9,})",
        f"Operating income                {op[1]:>10,}      {op[0]:>10,}",
        "",
        "Note 2 - Restatement. FY2025 figures above are as previously reported. Following the reclassification of",
        f"short-term lease costs, FY2025 selling, general and administrative expense has been restated upward by",
        f"USD {restate:,} thousand. No other line is affected. FY2026 figures already reflect the new treatment.",
    ])
    fields = [_num("op_income_2025_restated", op_restated_2025, tol=1.0), _num("op_income_2026", op[1], tol=1.0),
              _num("op_income_growth_pct", round(growth, 1), tol=0.15),
              _num("gross_margin_2026_pct", round(100 * (rev[1] - cogs[1]) / rev[1], 1), tol=0.15)]
    return _task("hard-restated-income", "Income statement with a restatement in the notes",
                 "The comparison year is restated in a footnote: growth must use the restated figure, not the one in the table.",
                 "doc_extraction",
                 "Using USD thousands: op_income_2025_restated = FY2025 operating income after the restatement in Note 2. "
                 "op_income_2026 = FY2026 operating income. op_income_growth_pct = growth from restated FY2025 to FY2026, "
                 "as a percentage with one decimal. gross_margin_2026_pct = FY2026 gross margin, one decimal.",
                 doc, fields)


def ocr_rent_roll(rng: random.Random) -> dict:
    as_of = date(2026, 12, 1)
    tenants = ["Apex Dental", "Bluebird Cafe", "Corner Pharmacy", "Delta Insurance", "Evergreen Yoga", "Fulton Legal",
               "Granite Bank", "Harbor Optics", "Ivy Tutoring", "Juno Salon", "Keystone Realty", "Lumen Labs",
               "Mason Tailors", "Nimbus Telecom", "Orchid Florist", "Pioneer Travel", "Quill Books", "Redline Fitness",
               "Summit Accounting", "Tidal Wellness", "Union Courier", "Vista Eyecare"]
    units, rows = [], []
    for n in range(1, 27):
        unit = f"{100 + n}"
        sf = rng.randrange(900, 4200)
        if n in (5, 12, 19, 23):  # vacant
            units.append((unit, sf, None, None, None))
            continue
        t = tenants.pop(0)
        rent_psf = round(rng.uniform(24, 46), 2)
        expiry = as_of + timedelta(days=rng.randrange(40, 1500))
        units.append((unit, sf, t, rent_psf, expiry))

    def ocr(s: str) -> str:  # typical scan damage: O for 0 in some numbers, l for 1
        return s.replace("0", "O", 1) if rng.random() < 0.3 else s.replace("1", "l", 1) if rng.random() < 0.2 else s

    lines = ["RIVERSIDE PLAZA - RENT ROLL AS OF 1 DECEMBER 2026 (scanned copy)", "",
             "Unit   Sq ft    Tenant                 Rent $/sf/yr   Lease expiry"]
    for k, (unit, sf, t, rent, exp) in enumerate(units):
        if k == 13:  # page break: header repeated and the last row of page 1 printed again
            lines += ["-- page 2 --", "Unit   Sq ft    Tenant                 Rent $/sf/yr   Lease expiry"]
            u0, sf0, t0, r0, e0 = units[k - 1]
            lines.append(f"{u0}    {sf0:>5,}    {t0 or 'VACANT':<22} {('%.2f' % r0) if r0 else '-':>12}   {e0.isoformat() if e0 else '-'}")
        lines.append(f"{ocr(unit)}    {ocr(f'{sf:>5,}')}    {t or 'VACANT':<22} {ocr('%.2f' % rent) if rent else '-':>12}   {exp.isoformat() if exp else '-'}")
    total_sf = sum(u[1] for u in units)
    leased = [u for u in units if u[2]]
    occ = 100 * sum(u[1] for u in leased) / total_sf
    annual = sum(u[1] * u[3] for u in leased)
    within12 = sum(1 for u in leased if u[4] <= date(2027, 12, 1))
    fields = [_num("occupancy_pct", round(occ, 1), tol=0.15), _num("annual_base_rent_usd", round(annual), tol=max(5.0, annual * 0.001)),
              _num("leases_expiring_12m", within12), _num("units", len(units))]
    return _task("hard-ocr-rent-roll", "Scanned rent roll: OCR damage and a repeated row at a page break",
                 "Scans turn 0 into O and 1 into l, and repeat rows across pages; totals must count each unit once.",
                 "doc_extraction",
                 "This rent roll was scanned: read O as 0 and l as 1 in numbers, and count a unit only once even if a row "
                 "is repeated after the page break. units = the number of distinct units. occupancy_pct = leased square feet "
                 "as a percentage of total square feet, one decimal. annual_base_rent_usd = sum over leased units of square "
                 "feet times rent per square foot per year, in dollars. leases_expiring_12m = leases expiring on or before "
                 "1 December 2027.",
                 "\n".join(lines), fields)


def quarterly_covenant(rng: random.Random) -> dict:
    quarters = ["Q1 2025", "Q2 2025", "Q3 2025", "Q4 2025", "Q1 2026", "Q2 2026", "Q3 2026", "Q4 2026"]
    ebitda = [round(rng.uniform(26, 31), 1) for _ in range(4)] + [0.0] * 4
    for k in range(4, 8):  # a downturn: quarterly EBITDA slides
        ebitda[k] = round(ebitda[k - 4] * rng.uniform(0.72, 0.86), 1)
    debt = [round(rng.uniform(372, 380) - 2.5 * k, 1) for k in range(8)]
    cash = [round(rng.uniform(18, 30), 1) for _ in range(8)]
    max_lev = 3.75
    tests = []
    for k in range(3, 8):
        ltm = sum(ebitda[k - 3:k + 1])
        tests.append((quarters[k], (debt[k] - cash[k]) / ltm, ltm))
    breach = next((q for q, lev, _ in tests if lev > max_lev), "none")
    last_q, last_lev, last_ltm = tests[-1]
    lines = ["NORTHBRIDGE FOODS LLC - QUARTERLY COMPLIANCE PACK (USD millions)", "",
             "Quarter    EBITDA (quarter)   Total debt   Cash"]
    lines += [f"{q:<10} {e:>10.1f}        {d:>9.1f}   {c:>5.1f}" for q, e, d, c in zip(quarters, ebitda, debt, cash)]
    lines += ["", f"Financial covenant: net debt / LTM EBITDA must not exceed {max_lev:.2f}x, tested each quarter-end from Q4 2025.",
              "LTM EBITDA = the sum of the last four quarters' EBITDA, including the test quarter."]
    fields = [{"key": "first_breach_quarter", "kind": "text", "expect": breach, "exact": True},
              _num("ltm_ebitda_q4_2026", round(last_ltm, 1), tol=0.11), _num("net_leverage_q4_2026", round(last_lev, 2), tol=0.011),
              {"key": "q4_2026_compliant", "kind": "bool", "expect": last_lev <= max_lev}]
    return _task("hard-quarterly-covenant", "Covenant tests across eight quarters (LTM EBITDA)",
                 "Leverage covenants are tested on trailing-twelve-month EBITDA each quarter, not on one quarter's figure.",
                 "research",
                 "Apply the covenant at each test date. first_breach_quarter = the first quarter (e.g. 'Q2 2026') in which the "
                 "covenant is breached, or 'none'. ltm_ebitda_q4_2026 = LTM EBITDA at Q4 2026, one decimal. "
                 "net_leverage_q4_2026 = net debt / LTM EBITDA at Q4 2026, two decimals. q4_2026_compliant = whether the "
                 "covenant is met at Q4 2026.",
                 "\n".join(lines), fields)


def letter_vs_table(rng: random.Random) -> dict:
    funds = ["Atlas Credit", "Beacon Infra", "Cobalt Buyout", "Drift Ventures", "Ember Real Estate", "Fjord Secondaries"]
    rows = []
    for f in funds:
        nav0 = round(rng.uniform(300, 900), 1)
        nav1 = round(nav0 * rng.uniform(0.94, 1.09), 1)
        dpi = round(rng.uniform(0.3, 1.4), 2)
        rows.append((f, nav0, nav1, dpi))
    table = ["Fund                 NAV 30 Jun 2026 ($m)   NAV 30 Sep 2026 ($m)   DPI (30 Sep)"]
    table += [f"{f:<20} {a:>14.1f}        {b:>14.1f}          {d:.2f}x" for f, a, b, d in rows]
    statements, wrong = [], []
    for k, (f, a, b, d) in enumerate(rows):
        chg = 100 * (b - a) / a
        sid = f"S{k + 1}"
        if k in (1, 4):  # wrong direction or wrong figure
            if k == 1:
                text = f"{f}'s NAV {'fell' if b >= a else 'rose'} {abs(chg):.1f}% over the quarter."
            else:
                text = f"{f} has returned {d + 0.15:.2f}x of paid-in capital to date (DPI)."
            wrong.append(sid)
        else:
            text = f"{f}'s NAV {'rose' if b >= a else 'fell'} about {round(abs(chg)):d}% over the quarter."  # rounding is fine
        statements.append(f"{sid}. {text}")
    total0, total1 = sum(r[1] for r in rows), sum(r[2] for r in rows)
    tchg = 100 * (total1 - total0) / total0
    statements.append(f"S7. Across the six funds, combined NAV {'grew' if total1 >= total0 else 'declined'} {abs(tchg):.1f}%.")
    statements.append(f"S8. {max(rows, key=lambda r: r[3])[0]} has the highest DPI of the six funds.")
    k9 = min(rows, key=lambda r: r[2])
    other = next(r for r in rows if r is not k9)
    statements.append(f"S9. {other[0]} ended the quarter with the smallest NAV of the six funds.")
    wrong.append("S9")
    doc = "\n".join(["QUARTERLY INVESTOR LETTER - EXCERPT", "", *statements, "", "APPENDIX - FUND TABLE", *table,
                     "", "Note: 'about N%' statements are rounded to the nearest whole percent."])
    return _task("hard-letter-vs-table", "Investor letter: nine claims, some rounded, some wrong",
                 "Reviewers must catch wrong figures and wrong directions without flagging statements that are only rounded.",
                 "data_qa",
                 "Check each numbered statement S1-S9 against the fund table. inconsistent = the ids of statements that "
                 "contradict the table: a wrong number, a wrong direction or a wrong ranking. A figure rounded as the note "
                 "allows is consistent. Return [] if none.",
                 doc, [{"key": "inconsistent", "kind": "set", "expect": sorted(wrong)}])


def capital_account(rng: random.Random) -> dict:
    commitment = 25_000_000
    events = []
    d = date(2023, 3, 15)
    called = 0
    for _ in range(6):
        amt = round(commitment * rng.choice([0.08, 0.1, 0.12, 0.15]))
        events.append((d, "Capital call", amt))
        called += amt
        d += timedelta(days=rng.randrange(120, 210))
    events.append((d, "Recallable distribution (return of capital)", -round(commitment * 0.05)))
    recall = round(commitment * 0.05)
    d += timedelta(days=150)
    events.append((d, "Distribution (gain)", -round(commitment * 0.07)))
    d += timedelta(days=90)
    events.append((d, "Capital call (re-call of recallable amount)", round(commitment * 0.04)))
    called += round(commitment * 0.04)
    events.sort()
    nav = round(called * rng.uniform(1.05, 1.25))
    distributed = recall + round(commitment * 0.07)
    # unfunded = commitment - calls + the recallable amount returned (it can be called again)
    unfunded = commitment - called + recall
    lines = ["LP CAPITAL ACCOUNT - Sable Ridge Partners IV, L.P. - Investor: Kestrel Family Office", f"Commitment: USD {commitment:,}", "",
             "Date         Activity                                          Amount (USD)"]
    lines += [f"{e[0].isoformat()}   {e[1]:<48} {e[2]:>14,}" for e in events]
    lines += ["", f"Capital account NAV at 30 September 2026: USD {nav:,}",
              "Recallable distributions restore unfunded commitment and may be called again."]
    paid_in = called
    fields = [_num("total_called_usd", called, tol=1.0), _num("unfunded_commitment_usd", unfunded, tol=1.0),
              _num("dpi", round(distributed / paid_in, 2), tol=0.011), _num("tvpi", round((distributed + nav) / paid_in, 2), tol=0.011)]
    return _task("hard-capital-account", "LP capital account: recallable distributions",
                 "Unfunded commitment and multiples change when distributions are recallable; easy to get wrong by one line.",
                 "reporting",
                 "From the capital account (USD): total_called_usd = all capital called, including re-calls. "
                 "unfunded_commitment_usd = commitment minus total called plus recallable distributions returned. "
                 "dpi = total distributions / total called, two decimals. tvpi = (total distributions + NAV) / total called, "
                 "two decimals.",
                 "\n".join(lines), fields)


BUILDERS = (schedule_of_investments, restated_income_statement, ocr_rent_roll, quarterly_covenant, letter_vs_table, capital_account)


def build() -> list[dict]:
    rng = random.Random(SEED)
    return [b(rng) for b in BUILDERS]


def write(path: Path) -> None:
    spec = json.loads(path.read_text())
    spec["tasks"] = [t for t in spec["tasks"] if t.get("type") != TYPE[0]] + build()
    spec["types"][TYPE[0]] = TYPE[1]
    spec["version"] = "2026-12-18-hard"
    path.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    from .config import ROOT
    write(ROOT / "data" / "bench" / "tasks.json")
