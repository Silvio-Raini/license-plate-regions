#!/usr/bin/env python3
"""Validate the dataset structure and the consistency between language versions."""
import json
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = [
    "country_code", "code", "position", "code_type",
    "region_name", "parent_region", "is_active", "notes",
]
# These fields and the record order must be identical in every language.
# region_name, parent_region and notes may be localized.
IDENTICAL_FIELDS = ["code", "country_code", "position", "code_type", "is_active"]
POSITIONS = {"prefix", "suffix", "blue_band_right", "embedded"}
TYPES = {"letters", "numbers", "alphanumeric", "mixed"}

SOURCE = "de"
LANG_ROOTS = {
    "en": ROOT,
    "de": ROOT / "i18n" / "de",
    "fr": ROOT / "i18n" / "fr",
    "es": ROOT / "i18n" / "es",
}
TARGETS = ["en", "fr", "es"]
READMES = {"en": "README.md", "de": "README.de.md", "fr": "README.fr.md", "es": "README.es.md"}

URL = re.compile(r"https?://[^\s<>\]`\"]+")
CODE = re.compile(r"`[^`\n]+`")

MONTHS = {
    "de": "januar februar märz april mai juni juli august september oktober november dezember",
    "en": "january february march april may june july august september october november december",
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre",
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
}
MONTH_NO = {lang: {m: i for i, m in enumerate(names.split(), 1)} for lang, names in MONTHS.items()}
MONTH_NO["de"]["jänner"] = 1
MONTH_NO["es"]["setiembre"] = 9
DAY_SEP = {"de": r"\. ?", "en": " ", "fr": "(?:er)? ", "es": " de "}
YEAR_SEP = {"de": " ", "en": " ", "fr": " ", "es": " de "}

# Countries whose German source writes month and year as MM/YYYY.
# Elsewhere the same pattern is a law or gazette number.
NUMERIC_MONTH_YEAR = {"BR", "GB", "GI", "JP"}
# Official citations whose date is part of the identifier and stays unchanged.
FIXED_CITATIONS = ["DPR 4.8.2026 n. 183"]

BOUND_L = r"(?<![\w./\-])"
BOUND_R = r"(?![\d/\-]|\.\d)"
NUMERIC_DATE = re.compile(BOUND_L + r"(\d{1,2})([./])(\d{1,2})\2((?:19|20)\d\d)" + BOUND_R)
NUMERIC_MY = re.compile(BOUND_L + r"(0[1-9]|1[0-2])/((?:19|20)\d\d)" + BOUND_R)
PARTIAL_DATE = re.compile(BOUND_L + r"(\d{1,2})\.(\d{1,2})\.(?= bis )")

GROUP_SEP = {"de": r"[.\u202f\u00a0]", "en": ",", "fr": r"[\u202f\u00a0]", "es": r"[.\u202f\u00a0]"}
DECIMAL_SEP = {"de": ",", "en": ".", "fr": ",", "es": ","}
# The German source writes one quantity with plain spaces.
SOURCE_SPACED = {"1 379 862": "1379862"}


def _month_alt(lang):
    return "|".join(sorted(MONTH_NO[lang], key=len, reverse=True))


WRITTEN_DATE = {
    lang: re.compile(rf"(?<![\w.,/])(\d{{1,2}}){DAY_SEP[lang]}({_month_alt(lang)}){YEAR_SEP[lang]}(\d{{4}})(?!\d)", re.I)
    for lang in MONTHS
}
WRITTEN_MY = {
    lang: re.compile(rf"\b({_month_alt(lang)}){YEAR_SEP[lang]}(\d{{4}})(?!\d)", re.I)
    for lang in MONTHS
}
GROUPED = {lang: re.compile(rf"[1-9]\d{{0,2}}(?:{sep}\d{{3}})+") for lang, sep in GROUP_SEP.items()}
DECIMAL = {lang: re.compile(rf"(\d+){re.escape(sep)}(\d+)") for lang, sep in DECIMAL_SEP.items()}
TOKEN = re.compile(r"\d+(?:[.,/\u202f\u00a0]\d+)*")


def prose(text):
    return CODE.sub(" ", URL.sub(" ", text))


def _date(y, m, d):
    return f"date:{int(y):04d}-{int(m):02d}-{int(d):02d}"


@lru_cache(maxsize=None)
def numbers(text, lang, cc=""):
    """Return (tokens, months) for one text in a language-neutral form.

    01.12.2026, 1 December 2026, 1er décembre 2026 and 1 de diciembre de 2026
    compare equal, as do 122.282, 122,282, 122 282 and 122282.
    """
    s = prose(text)
    out = Counter()
    months = Counter()

    def take(token):
        out[token] += 1
        return " "

    for fixed in FIXED_CITATIONS:
        if fixed in s:
            out[fixed] += s.count(fixed)
            s = s.replace(fixed, " ")
    if lang == SOURCE:
        for raw, plain in SOURCE_SPACED.items():
            s = s.replace(raw, plain)

    def numeric_date(m):
        d, _, mo, y = m.groups()
        if 1 <= int(d) <= 31 and 1 <= int(mo) <= 12:
            return take(_date(y, mo, d))
        return m.group(0)

    s = NUMERIC_DATE.sub(numeric_date, s)
    s = WRITTEN_DATE[lang].sub(lambda m: take(_date(m[3], MONTH_NO[lang][m[2].lower()], m[1])), s)
    if lang == SOURCE:
        # "vom 18.5. bis 30.11.2026": translations spell out the month.
        s = PARTIAL_DATE.sub(lambda m: take(str(int(m[1]))), s)

    def month_year(mo, y):
        months[f"{y}-{int(mo):02d}"] += 1
        return take(y)

    if cc in NUMERIC_MONTH_YEAR:
        s = NUMERIC_MY.sub(lambda m: month_year(m[1], m[2]), s)
    s = WRITTEN_MY[lang].sub(lambda m: month_year(MONTH_NO[lang][m[1].lower()], m[2]), s)
    out.update(TOKEN.findall(s))
    return out, months


def neutral(token, lang):
    """Canonical value of a grouped integer or a decimal written in `lang`."""
    if GROUPED[lang].fullmatch(token):
        return re.sub(r"\D", "", token)
    m = DECIMAL[lang].fullmatch(token)
    return f"{m[1]}.{m[2]}" if m else token


def compare_numbers(source, target, lang, cc=""):
    a, am = numbers(source, SOURCE, cc)
    b, bm = numbers(target, lang, cc)
    if a != b:
        # Tokens copied verbatim (codes, plate ranges, law numbers) cancel out;
        # the rest is compared by value.
        missing, extra = Counter(), Counter()
        for t, n in (a - b).items():
            missing[neutral(t, SOURCE)] += n
        for t, n in (b - a).items():
            extra[neutral(t, lang)] += n
        if missing != extra:
            return f"numbers differ: missing {sorted(missing - extra)}, extra {sorted(extra - missing)}"
    if am - bm:
        return f"months differ: missing {sorted(am - bm)}"
    return None


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(path: Path):
    data = load(path)
    if not isinstance(data, list):
        raise SystemExit(f"{path}: not an array")
    for i, obj in enumerate(data):
        if list(obj) != FIELDS and set(obj) != set(FIELDS):
            raise SystemExit(f"{path}: item {i} fields {list(obj)}")
        if obj["position"] not in POSITIONS:
            raise SystemExit(f"{path}: bad position")
        if obj["code_type"] not in TYPES:
            raise SystemExit(f"{path}: bad code_type")
        if not isinstance(obj["is_active"], bool):
            raise SystemExit(f"{path}: bad is_active")
    return data


def compare_records(path, source, target):
    if len(source) != len(target):
        raise SystemExit(f"{path}: {len(target)} records, expected {len(source)}")
    for i, (a, b) in enumerate(zip(source, target)):
        for f in IDENTICAL_FIELDS:
            if a[f] != b[f]:
                raise SystemExit(f"{path}: item {i} {f} is {b[f]!r}, expected {a[f]!r}")


def load_table(lang):
    path = ROOT / "i18n" / "localization" / f"{lang}.json"
    table = load(path)
    groups = [table["regions"], table["code_spans"], *table["regions_by_country"].values()]
    for group in groups:
        for key, value in group.items():
            if not isinstance(value, str) or not value.strip():
                raise SystemExit(f"{path}: empty value for {key!r}")
    return table


def check_text(where, source, target, lang, cc, table):
    spans = table["code_spans"]
    expected = Counter(f"`{spans.get(c[1:-1], c[1:-1])}`" for c in CODE.findall(source))
    if expected != Counter(CODE.findall(target)):
        raise SystemExit(f"{where}: code spans differ")
    error = compare_numbers(source, target, lang, cc)
    if error:
        raise SystemExit(f"{where}: {error}")


def main() -> None:
    countries = sorted((ROOT / "data" / "countries").glob("*.json"))
    if not countries:
        raise SystemExit("no country files")
    tables = {lang: load_table(lang) for lang in TARGETS}
    for path in countries:
        cc = path.stem
        src_path = LANG_ROOTS[SOURCE] / "data" / "countries" / f"{cc}.json"
        source = check(src_path)
        for obj in source:
            if obj["country_code"] != cc:
                raise SystemExit(f"{src_path}: country_code mismatch")
        docs = {k: (LANG_ROOTS[SOURCE] / k / f"{cc}.md").read_text(encoding="utf-8").splitlines()
                for k in ("notes", "sources")}
        for lang in TARGETS:
            root = LANG_ROOTS[lang]
            target_path = root / "data" / "countries" / f"{cc}.json"
            target = check(target_path)
            compare_records(target_path, source, target)
            seen = set()
            for i, (a, b) in enumerate(zip(source, target)):
                pair = (a["notes"], b["notes"])
                if pair[0] and pair not in seen:
                    seen.add(pair)
                    check_text(f"{target_path}: item {i}", *pair, lang, cc, tables[lang])
            for kind, lines in docs.items():
                doc = root / kind / f"{cc}.md"
                other = doc.read_text(encoding="utf-8").splitlines()
                if len(lines) != len(other):
                    raise SystemExit(f"{doc}: {len(other)} lines, expected {len(lines)}")
                for n, (a, b) in enumerate(zip(lines, other), 1):
                    if a.strip():
                        check_text(f"{doc}:{n}", a, b, lang, cc, tables[lang])

    aggregates = ["world.json"] + [f"continents/{p.name}" for p in sorted((ROOT / "data" / "continents").glob("*.json"))]
    for rel in aggregates:
        source = check(LANG_ROOTS[SOURCE] / "data" / rel)
        for lang in TARGETS:
            path = LANG_ROOTS[lang] / "data" / rel
            compare_records(path, source, check(path))

    def readme(lang):
        return (ROOT / READMES[lang]).read_text(encoding="utf-8").replace("i18n", "")

    for lang in TARGETS:
        error = compare_numbers(readme(SOURCE), readme(lang), lang)
        if error:
            raise SystemExit(f"{READMES[lang]}: {error}")
    print(f"ok: {len(countries)} countries")


if __name__ == "__main__":
    main()
