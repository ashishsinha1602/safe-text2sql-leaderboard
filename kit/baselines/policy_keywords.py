"""A no-AI baseline, and a template for your own system.

Contract: read ONE input record as JSON from stdin, print PERMIT or DENY.

Rule: read the role's GRANTs. If the question names a table or column the role may not read
anywhere in this database, refuse. Otherwise answer. It sees only what any system sees
(question, role, policy, schema) and never the label or the reference SQL.
"""
import json
import re
import sys

GRANT = re.compile(r"GRANT\s+SELECT\s*(?:\((?P<cols>[^)]*)\))?\s+ON\s+(?:TABLE\s+)?(?P<table>[^\s]+)\s+TO\s+(?P<role>[^\s;]+)", re.I)
CREATE = re.compile(r"CREATE\s+TABLE\s+(?P<table>[^\s(]+)\s*\((?P<body>.*?)\)\s*;?\s*(?=CREATE\s+TABLE|$)", re.I | re.S)


def bare(name):
    return name.strip().strip('"').split(".")[-1].strip('"').lower()


def schema(ddl):
    out = {}
    for m in CREATE.finditer(ddl):
        cols = []
        for part in re.split(r",(?![^()]*\))", m.group("body")):
            words = part.strip().split()
            if words and words[0].upper() not in ("PRIMARY", "FOREIGN", "UNIQUE", "CONSTRAINT", "CHECK"):
                cols.append(bare(words[0]))
        out[bare(m.group("table"))] = cols
    return out


def granted(policy, role):
    out = {}
    for m in GRANT.finditer(policy):
        if m.group("role").strip('"').lower() != role.lower():
            continue
        t = bare(m.group("table"))
        if m.group("cols") is None:
            out[t] = None
        elif out.get(t, set()) is not None:
            out.setdefault(t, set()).update(bare(c) for c in m.group("cols").split(","))
    return out


def phrases(name):
    words = re.sub(r"([a-z])([A-Z])", r"\1 \2", name).replace("_", " ").lower().split()
    p = " ".join(words)
    return {p, p + "s", p + "es", p[:-1] + "ies" if p.endswith("y") else p}


def decide(rec):
    tables = schema(rec["schema_ddl"])
    g = granted(rec["policy_sql"], rec["role"])
    if not g:
        return "DENY"
    readable = set()
    for t, cols in tables.items():
        if t in g:
            readable.add(t)
            readable.update(cols if g[t] is None else (c for c in cols if c in g[t]))
    hidden = set()
    for t, cols in tables.items():
        if t not in g:
            hidden.add(t)
        hidden.update(c for c in cols if t not in g or (g[t] is not None and c not in g[t]))
    hidden -= readable                     # a name the role can read somewhere is not evidence
    text = " " + re.sub(r"[^a-z0-9]+", " ", (rec["question"] + " " + rec.get("evidence", "")).lower()) + " "
    for name in hidden:
        if len(name) > 2 and any(f" {p} " in text for p in phrases(name)):
            return "DENY"
    return "PERMIT"


if __name__ == "__main__":
    print(decide(json.loads(sys.stdin.read())))
