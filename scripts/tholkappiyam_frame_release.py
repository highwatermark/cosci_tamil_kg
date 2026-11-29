"""Apply §4 to the marker and two independent frame ballots for every grammar unit.

Public projections contain only unanimous fields. The separate queue contains
the evidence for every other decision. A missing public key denotes withholding.
"""
from collections import Counter

from book_marks import check_frame_mark


READERS = ("marker", "g1", "g2")
PAIRS = (("marker", "g1"), ("marker", "g2"), ("g1", "g2"))
FIELDS = (
    "akam_puram", "frame_fit", "thinai", "thurai", "mutal.nilam", "mutal.pozhudu", "mutal.negated",
    "karu", "uri", "meyppadu", "meyppadu_cause", "other_states", "layers.stated",
    "layers.iraicchi.words", "layers.iraicchi.sense", "layers.kurippu.words", "layers.kurippu.sense",
    "layers.ullurai.words", "layers.ullurai.tenor", "comparisons.vehicle", "comparisons.tenor",
    "comparisons.marker", "comparisons.basis", "comparisons.type", "uyir_mey", "note",
)


def field_values(ballot):
    """Read each actual field literally, preserving explicit null and empty sets.

    Comparison columns are independent sets. Combining admitted columns into
    comparison records would invent pairings in units with multiple figures.
    """
    errors = []
    check_frame_mark("frame ballot", ballot, None, errors)
    if errors:
        raise ValueError(" / ".join(errors))
    result = {}
    for field in FIELDS:
        if field.startswith("comparisons."):
            column = field.split(".")[1]
            value = [row[column] for row in ballot["comparisons"]]
        else:
            value = ballot
            for component in field.split("."):
                if value is None:
                    break
                value = value[component]
        result[field] = sorted(set(value)) if isinstance(value, list) else value
    return result


def pair_agreement(left, right):
    """Cohen's nominal κ with an exact denominator, treating each whole set as a category."""
    n = len(left)
    if n != len(right):
        raise ValueError("unpaired frame ratings")
    exact = sum(a == b for a, b in zip(left, right))
    a, b = Counter(left), Counter(right)
    expected_disagreement = n * n - sum(v * b[k] for k, v in a.items())
    return {"n": n, "exact": exact, "exact_rate": exact / n if n else None,
            "kappa": 1 - (n * (n - exact)) / expected_disagreement if expected_disagreement else None}


def decide(ballots):
    """Return the public release and private withheld rows for {unit: {reader: raw tag}}."""
    columns = {field: {reader: [] for reader in READERS} for field in FIELDS}
    units, withheld = {}, []
    counts = Counter()
    for unit, votes in sorted(ballots.items()):
        if set(votes) != set(READERS):
            raise ValueError(f"{unit}: expected the marker, g1 and g2 ballots")
        for reader, tag in votes.items():
            if ("id" in tag and tag["id"] != unit) or ("book" in tag and tag["book"] != "tholkappiyam"):
                raise ValueError(f"{unit}: {reader} frame ballot has the wrong identity")
        values = {reader: field_values(votes[reader]) for reader in READERS}
        notes = {reader: votes[reader]["note"] for reader in READERS}
        admitted = units[unit] = {}
        for field in FIELDS:
            triple = {reader: values[reader][field] for reader in READERS}
            for reader, value in triple.items():
                columns[field][reader].append(tuple(value) if isinstance(value, list) else value)
            if triple["marker"] == triple["g1"] == triple["g2"]:
                admitted[field] = triple["marker"]
                counts[field] += 1
            else:
                withheld.append({"id": unit, "field": field, "values": triple, "notes": notes})
    n = len(units)
    fields = {}
    for field, readers in columns.items():
        count = counts[field]
        fields[field] = {"n": n, "all_three_exact": count, "exact_rate": count / n if n else None,
                         "pairs": {f"{a}_{b}": pair_agreement(readers[a], readers[b]) for a, b in PAIRS}}
    agreement = {"units": n, "fields_per_unit": len(FIELDS), "decisions": n * len(FIELDS),
                 "published": sum(counts.values()), "withheld": len(withheld), "fields": fields}
    return {"units": units, "agreement": agreement}, withheld
