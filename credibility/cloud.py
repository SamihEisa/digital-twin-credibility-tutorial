"""Normal cloud membership (Eqs. 9–10 and Algorithm 1)."""

from math import exp, fsum, isfinite
from random import Random

from .evidence import singleton_mass

DIVISOR = 2.355
HYPER_ENTROPY = 0.01


def parameters(intervals):
    """Return (Ex, En, He) per interval, in Excellent → Poor order."""
    result = []
    for low, high in intervals:
        if not isfinite(low) or not isfinite(high) or high <= low:
            raise ValueError("Cloud intervals must be finite and increasing")
        result.append(((low + high) / 2, (high - low) / DIVISOR, HYPER_ENTROPY))
    if len(result) != 4:
        raise ValueError("Provide one interval per credibility grade")
    return tuple(result)


def cloud_mass(value, intervals, *, seed=None):
    """Use En directly for deterministic replay or draw one En' per grade."""
    if not isfinite(value):
        raise ValueError("Observation must be finite")
    rng = Random(seed) if seed is not None else None
    log_memberships = []
    for center, entropy, hyper_entropy in parameters(intervals):
        spread = rng.gauss(entropy, hyper_entropy) if rng is not None else entropy
        if spread == 0:
            raise ValueError("Cloud spread is zero")
        log_memberships.append(-0.5 * ((value - center) / spread) ** 2)
    peak = max(log_memberships)
    return singleton_mass([exp(item - peak) for item in log_memberships])


def mean_squared_error(reference, twin):
    pairs = tuple(zip(reference, twin, strict=True))
    if not pairs or any(not isfinite(x) or not isfinite(y) for x, y in pairs):
        raise ValueError("Provide paired, finite, nonempty observations")
    return fsum((x - y) ** 2 for x, y in pairs) / len(pairs)
