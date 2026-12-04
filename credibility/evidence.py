"""Dempster–Shafer primitives and the Shi et al. weighting pipeline."""

from dataclasses import dataclass
from itertools import combinations
from math import comb, exp, fsum, isfinite, log2, sqrt

Focal = frozenset[str]
Mass = dict[Focal, float]
GRADES = ("Excellent", "Good", "Fair", "Poor")


def normalize(values):
    """Normalize nonnegative values with a positive total."""
    values = tuple(values)
    if any(not isfinite(x) or x < 0 for x in values):
        raise ValueError("Expected finite, nonnegative values")
    total = fsum(values)
    if total <= 0:
        raise ValueError("Cannot normalize a zero total")
    return tuple(x / total for x in values)


def singleton_mass(row):
    """Convert a four-column paper row to a BPA, explicitly normalizing it."""
    if len(row) != len(GRADES):
        raise ValueError("Expected four grade columns")
    return {frozenset({grade}): x for grade, x in zip(GRADES, normalize(row)) if x}


def vector(mass):
    """Project a BPA onto the four singleton grades in paper order."""
    return tuple(mass.get(frozenset({grade}), 0.0) for grade in GRADES)


def validate_mass(mass):
    if any(not isinstance(key, frozenset) or not key for key in mass):
        raise ValueError("Focal sets must be nonempty frozensets")
    if any(not isfinite(x) or x < 0 for x in mass.values()):
        raise ValueError("Masses must be finite and nonnegative")
    if abs(fsum(mass.values()) - 1) > 1e-10:
        raise ValueError("BPA must sum to one")


def belief(mass, proposition):
    validate_mass(mass)
    return fsum(x for focal, x in mass.items() if focal <= proposition)


def plausibility(mass, proposition):
    validate_mass(mass)
    return fsum(x for focal, x in mass.items() if focal & proposition)


def dempster(left, right):
    """Return the orthogonal sum and pre-normalization conflict K (Eqs. 3–4)."""
    validate_mass(left)
    validate_mass(right)
    products = {}
    for a, first in left.items():
        for b, second in right.items():
            overlap = a & b
            products[overlap] = products.get(overlap, 0.0) + first * second
    conflict = products.pop(frozenset(), 0.0)
    # Sum compatible products directly to avoid cancellation in 1 - K.
    total = fsum(products.values())
    if total == 0:
        raise ValueError("Dempster combination is undefined at total conflict")
    return {key: value / total for key, value in products.items() if value}, conflict


def combine(masses):
    masses = tuple(masses)
    if not masses:
        raise ValueError("Provide at least one BPA")
    result = masses[0].copy()
    validate_mass(result)
    for mass in masses[1:]:
        result, _ = dempster(result, mass)
    return result


def distance(left, right):
    """Jousselme distance (Eqs. 5–6), using only the union of focal supports."""
    validate_mass(left)
    validate_mass(right)
    delta = {key: left.get(key, 0.0) - right.get(key, 0.0) for key in left.keys() | right.keys()}
    squared = fsum(
        x * y * len(a & b) / len(a | b)
        for a, x in delta.items()
        for b, y in delta.items()
    ) / 2
    return sqrt(max(0.0, squared))


def deng_entropy(mass):
    """Equation 7 with log base 2 and the convention 0 log 0 = 0."""
    validate_mass(mass)
    return -fsum(x * (log2(x) - log2(2 ** len(key) - 1)) for key, x in mass.items() if x)


def sufficiency(scores):
    """Relative source sufficiency from positive-scale quality scores (Eq. 16)."""
    scaled = normalize(scores)
    peak = max(scaled)
    return tuple(score / peak for score in scaled)


def weighted_average(masses, weights):
    masses, weights = tuple(masses), normalize(weights)
    if len(masses) != len(weights):
        raise ValueError("Provide one weight per BPA")
    average = {}
    for mass, weight in zip(masses, weights):
        validate_mass(mass)
        for key, value in mass.items():
            average[key] = average.get(key, 0.0) + weight * value
    return average


def murphy(masses):
    """Average n inputs and combine n copies of that average."""
    average = weighted_average(masses, [1] * len(masses))
    return combine([average] * len(masses))


def yuan(masses, quality=None):
    """Yuan et al. support × information volume, with optional quality multiplier.

    The multiplier is a tutorial adaptation for comparison when quality is known.
    """
    quality = [1] * len(masses) if quality is None else quality
    if len(quality) != len(masses):
        raise ValueError("Provide one quality value per BPA")
    support = [fsum(1 - distance(a, b) for j, b in enumerate(masses) if i != j)
               for i, a in enumerate(masses)]
    if not any(support):
        raise ValueError("Yuan weights have zero total support")
    weights = [s * exp(deng_entropy(m)) * q for s, m, q in zip(support, masses, quality)]
    return combine([weighted_average(masses, weights)] * len(masses))


def belief_js(left, right):
    """Jensen–Shannon divergence over the focal-set distributions."""
    validate_mass(left)
    validate_mass(right)
    terms = []
    for key in left.keys() | right.keys():
        a = left.get(key, 0.0)
        b = right.get(key, 0.0)
        midpoint = (a + b) / 2
        if a:
            terms.append(a * log2(a / midpoint))
        if b:
            terms.append(b * log2(b / midpoint))
    return max(0.0, fsum(terms) / 2)


def xiao_style(masses, quality=None):
    """Comparator reconstructed from BJS and belief entropy.

    Use inverse mean divergence as support. If every included source agrees
    exactly, reciprocal supports have the same limiting value.
    """
    quality = [1] * len(masses) if quality is None else quality
    if len(quality) != len(masses):
        raise ValueError("Provide one quality value per BPA")
    support = [
        fsum(belief_js(a, b) for j, b in enumerate(masses) if i != j)
        for i, a in enumerate(masses)
    ]
    inverse_support = [1 / value if value else 1.0 for value in support]
    weights = [s * exp(deng_entropy(m)) * q
               for s, m, q in zip(inverse_support, masses, quality)]
    return combine([weighted_average(masses, weights)] * len(masses))


def shapley_values(coalitions, n):
    """Exact Eq. 11 using integer bit masks for subsets."""
    return tuple(
        fsum(
            (coalitions[mask | (1 << i)] - value) / (n * comb(n - 1, mask.bit_count()))
            for mask, value in coalitions.items()
            if not (mask & (1 << i))
        )
        for i in range(n)
    )


class NegativeTrustError(ValueError):
    """A signed Shapley contribution cannot be used directly as a BPA weight."""

    def __init__(self, shapley):
        self.shapley = shapley
        super().__init__("Coalition convention yielded negative Shapley trust")


@dataclass(frozen=True)
class FusionTrace:
    distances: tuple
    similarities: tuple
    coalitions: dict
    shapley: tuple
    trust: tuple
    entropy: tuple
    information: tuple
    adjusted_information: tuple
    weights: tuple
    average: Mass
    fused: Mass


def improved(masses, quality=None, *, similarity="pairs", singleton=0.55):
    """Sections 3.3–3.4, with explicit conventions for Eqs. 20 and 23.

    Quality supplies either evidence sufficiency or indicator importance.
    The printed-divisor variant divides the ordered off-diagonal sum by
    coalition size, following one literal reading of Eq. 20.
    """
    n = len(masses)
    if not 1 <= n <= 12:
        raise ValueError("Exact tutorial Shapley supports 1 to 12 sources")
    if similarity not in {"pairs", "printed-divisor"} or not 0 <= singleton <= 1:
        raise ValueError("Invalid coalition similarity configuration")
    quality = normalize([1] * n if quality is None else quality)
    if len(quality) != n:
        raise ValueError("Provide one quality value per BPA")
    distances = tuple(tuple(distance(a, b) for b in masses) for a in masses)
    similarities = tuple(tuple(1 - x for x in row) for row in distances)
    coalitions = {0: 0.0}
    for mask in range(1, 1 << n):
        members = [i for i in range(n) if mask & (1 << i)]
        pair_values = [similarities[i][j] for i, j in combinations(members, 2)]
        if not pair_values:
            average_similarity = singleton
        elif similarity == "pairs":
            average_similarity = fsum(pair_values) / len(pair_values)
        else:
            average_similarity = 2 * fsum(pair_values) / len(members)
        gain = 1 / (1 + exp(-10 * (average_similarity - 0.55))) - 0.5
        initial_value = fsum(quality[i] for i in members)
        coalitions[mask] = initial_value * (1 + gain)
    shapley = shapley_values(coalitions, n)
    if min(shapley) < -1e-12:
        raise NegativeTrustError(shapley)
    trust = normalize(max(0.0, value) for value in shapley)
    entropy = tuple(deng_entropy(m) for m in masses)
    information = normalize(exp(x) for x in entropy)
    adjusted = normalize(x * q for x, q in zip(information, quality))
    weights = normalize(t * a for t, a in zip(trust, adjusted))
    average = weighted_average(masses, weights)
    fused = combine([average] * n)
    return FusionTrace(distances, similarities, coalitions, shapley, trust,
                       entropy, information, adjusted, weights, average, fused)
