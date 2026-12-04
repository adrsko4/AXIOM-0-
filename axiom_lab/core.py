"""Small dependency-free reference routines for research protocol checks.
No device measurement, model fitting, attestation or trust inference is performed.
"""
from dataclasses import dataclass
from math import isfinite


def finite_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and isfinite(value)


def residual_score(observed, expected, upper):
    """Squared whitened residual using supplied upper Cholesky factor Q=L.T L.
    Caller must supply a separately fitted and validated model. Missing data fail closed.
    """
    n = len(observed)
    if n == 0 or len(expected) != n or len(upper) != n or any(len(row) != n for row in upper):
        raise ValueError('incompatible dimensions')
    if not all(finite_number(v) for v in [*observed, *expected, *(v for row in upper for v in row)]):
        raise ValueError('non-finite or missing feature/factor')
    if any(upper[i][i] <= 0 or any(upper[i][j] != 0 for j in range(i)) for i in range(n)):
        raise ValueError('factor must be upper triangular with positive diagonal')
    r = [a-b for a,b in zip(observed, expected)]
    score = sum(sum(upper[i][j]*r[j] for j in range(i,n))**2 for i in range(n))
    if not isfinite(score):
        raise ValueError('non-finite score')
    return score


def decision(score, retest_threshold, anomaly_threshold):
    """Illustrative policy; thresholds must be calibrated on training groups."""
    if not all(finite_number(v) for v in (retest_threshold, anomaly_threshold)) or not 0 <= retest_threshold < anomaly_threshold:
        raise ValueError('invalid thresholds')
    if not finite_number(score) or score < 0:
        return 'INCONCLUSIVE'
    if score >= anomaly_threshold:
        return 'ANOMALY'
    if score >= retest_threshold:
        return 'RETEST'
    return 'PASS'


@dataclass(frozen=True)
class Probe:
    name: str
    estimated_ms: float


def plan_probes(probes, window_ms, fraction, *, consent=False, mode='PASSIVE'):
    """Select prefix-fitting candidates in supplied order. No kernels are launched.
    Budget concerns estimated time only, not workload overhead. LIVE is disabled.
    """
    if mode not in {'PASSIVE','LIVE','GENESIS','PREFLIGHT'}:
        raise ValueError('unknown mode')
    if not finite_number(window_ms) or window_ms <= 0 or not finite_number(fraction) or not 0 <= fraction <= 1:
        raise ValueError('invalid budget')
    if mode in {'PASSIVE','LIVE'} or consent is not True:
        return []
    selected, remaining = [], window_ms*fraction
    seen = set()
    for p in probes:
        if not isinstance(p.name,str) or not p.name or p.name in seen or not finite_number(p.estimated_ms) or p.estimated_ms <= 0:
            raise ValueError('invalid or duplicate probe')
        seen.add(p.name)
        if p.estimated_ms <= remaining:
            selected.append(p)
            remaining -= p.estimated_ms
    return selected


def zero_cluster_upper(k, alpha=0.05):
    """Exact upper bound for independent cluster-event risk with zero events."""
    if isinstance(k, bool) or not isinstance(k,int) or k <= 0 or not finite_number(alpha) or not 0 < alpha < 1:
        raise ValueError('invalid cluster count or alpha')
    return 1-alpha**(1/k)


def check_group_split(train_groups, test_groups):
    """Fail if physical-device groups are missing or overlap."""
    train, test = set(train_groups), set(test_groups)
    if not train or not test or not all(isinstance(g,str) and g.strip() for g in train|test):
        raise ValueError('missing group identifiers')
    if train & test:
        raise ValueError('group leakage')
    return True


def metrics(rows):
    """Trial-level descriptive rates only; no independence or confidence claims."""
    counts = {label:{d:0 for d in ('PASS','RETEST','ANOMALY','INCONCLUSIVE')} for label in ('matched','mismatched')}
    for label, outcome in rows:
        if label not in counts or outcome not in counts[label]:
            raise ValueError('unknown label or decision')
        counts[label][outcome] += 1
    m, u = counts['matched'], counts['mismatched']
    nm, nu = sum(m.values()), sum(u.values())
    def rate(a,b): return a/b if b else None
    return {'counts':counts, 'far':rate(u['PASS'],nu), 'frr':rate(m['ANOMALY'],nm),
            'matched_non_admission':rate(nm-m['PASS'],nm),
            'coverage':rate(m['PASS']+m['ANOMALY']+u['PASS']+u['ANOMALY'],nm+nu)}
