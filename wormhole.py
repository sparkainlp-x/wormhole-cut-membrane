# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""wormhole-cut-membrane: classical toy simulation.

Two phase-oscillator membranes (rings of N=48) joined by cut-and-reglue
surgery ("wormhole" throat), higher-dimensional crystallization cells,
and two EXTERNAL observers with complementary limited views.

Classical toy only. No claims about real wormholes, spacetime, gravity,
quantum mechanics, brains, or living systems. D is geometric overlap only.
Stdlib only.
"""
import math
import random

TWO_PI = 2.0 * math.pi


def wrap(a):
    """Wrap an angle to [-pi, pi)."""
    return (a + math.pi) % TWO_PI - math.pi


def order_parameter(phases):
    """r = |mean exp(i phi)| over all phases."""
    s = 0.0
    c = 0.0
    for p in phases:
        s += math.sin(p)
        c += math.cos(p)
    n = len(phases)
    return math.hypot(s / n, c / n)


# ----------------------------------------------------------------------
# Graph construction.
# Adjacency: adj[i] = list of (j, kappa, phase_offset).
# A twisted edge carries phase_offset = pi (repulsive bridge).
# ----------------------------------------------------------------------

def ring_edges(n):
    return [(i, (i + 1) % n) for i in range(n)]


def build_two_ring(n, mode, kappa=1.0):
    """Two rings A (0..n-1) and B (n..2n-1) under surgery `mode`.

    Modes: uncut, single, throat, single2k, single_twist, throat_twist.
    Cut removes the within-ring edge (0,1) on each ring.
    Bridges connect A0-B0 and (throat) A1-B1.
    """
    adj = [[] for _ in range(2 * n)]

    def add(i, j, k, off=0.0):
        adj[i].append((j, k, off))
        adj[j].append((i, k, off))

    for a, b in ring_edges(n):
        add(a, b, kappa)            # ring A
        add(a + n, b + n, kappa)    # ring B

    def cut(ring_offset):
        i, j = ring_offset + 0, ring_offset + 1
        adj[i] = [(x, k, o) for (x, k, o) in adj[i] if x != j]
        adj[j] = [(x, k, o) for (x, k, o) in adj[j] if x != i]

    if mode == "uncut":
        return adj
    if mode not in ("single", "throat", "single2k", "single_twist",
                    "throat_twist"):
        raise ValueError("unknown mode %r" % mode)
    cut(0)
    cut(n)
    if mode == "single":
        add(0, n, kappa)
    elif mode == "throat":
        add(0, n, kappa)
        add(1, n + 1, kappa)
    elif mode == "single2k":
        add(0, n, 2.0 * kappa)
    elif mode == "single_twist":
        add(0, n, kappa, off=math.pi)
    elif mode == "throat_twist":
        add(0, n, kappa)
        add(1, n + 1, kappa, off=math.pi)
    return adj


def build_single_ring(n, chords=(), kappa=1.0):
    """One ring plus optional chord edges (i, j) at kappa."""
    adj = [[] for _ in range(n)]

    def add(i, j, k, off=0.0):
        adj[i].append((j, k, off))
        adj[j].append((i, k, off))

    for a, b in ring_edges(n):
        add(a, b, kappa)
    for (i, j) in chords:
        add(i, j, kappa)
    return adj


def is_connected(adj):
    """True if the graph is a single connected component."""
    seen = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for (j, _k, _o) in adj[i]:
            if j not in seen:
                seen.add(j)
                stack.append(j)
    return len(seen) == len(adj)


# ----------------------------------------------------------------------
# Dynamics: Kuramoto Euler step, optional Gaussian noise.
# ----------------------------------------------------------------------

def step(phases, adj, omega, dt, noise_sigma=0.0, rng=None):
    """noise_sigma may be a float (all sites) or a per-site list."""
    n = len(phases)
    per_site = isinstance(noise_sigma, (list, tuple))
    new = [0.0] * n
    for i in range(n):
        s = 0.0
        pi = phases[i]
        for (j, k, off) in adj[i]:
            s += k * math.sin(phases[j] - pi + off)
        v = omega[i] + s
        ns = noise_sigma[i] if per_site else noise_sigma
        if ns > 0.0:
            v += ns * rng.gauss(0.0, 1.0) / math.sqrt(dt)
        new[i] = pi + dt * v
    return new


def run_trajectory(adj, omega, steps, dt, noise_sigma=0.0, seed=0,
                   init=None):
    rng = random.Random(seed)
    if init is None:
        phases = [rng.uniform(-math.pi, math.pi) for _ in range(len(adj))]
    else:
        phases = list(init)
    traj = [phases]
    for _ in range(steps):
        phases = step(phases, adj, omega, dt, noise_sigma, rng)
        traj.append(phases)
    return traj


def omegas(n, seed, spread=0.05):
    rng = random.Random(seed)
    return [rng.uniform(-spread, spread) for _ in range(n)]


# ----------------------------------------------------------------------
# Kick / transit / fidelity (twin-run design).
# ----------------------------------------------------------------------

def kick_response(adj, omega, inject, read, kick=1.0, dt=0.05, T=20.0,
                  seed=0):
    """Twin runs (kicked vs unkicked, same seed). Returns
    (times, deviation_series at the read site)."""
    steps = int(T / dt)
    n = len(adj)
    init = [0.0] * n
    base = run_trajectory(adj, omega, steps, dt, 0.0, seed, init=init)
    kicked_init = list(init)
    kicked_init[inject] += kick
    kick_traj = run_trajectory(adj, omega, steps, dt, 0.0, seed,
                               init=kicked_init)
    dev = []
    for t in range(steps + 1):
        dev.append(wrap(kick_traj[t][read] - base[t][read]))
    times = [t * dt for t in range(steps + 1)]
    return times, dev


def transit_time(times, dev, threshold):
    """First time |dev| >= threshold, else None (non-arrival)."""
    for t, d in zip(times, dev):
        if abs(d) >= threshold:
            return t
    return None


def peak_fidelity(dev, kick=1.0):
    """Peak |dev| / kick (unsigned)."""
    return max(abs(d) for d in dev) / kick


def signed_fidelity(dev, kick=1.0):
    """Deviation extremum with largest absolute value, keeping sign,
    divided by the kick amplitude."""
    best = max(dev, key=lambda d: abs(d))
    return best / kick


# ----------------------------------------------------------------------
# Crystallization cells.
# ----------------------------------------------------------------------

def lattice_edges_2d(nx, ny):
    edges = []
    for x in range(nx):
        for y in range(ny):
            i = x * ny + y
            edges.append((i, ((x + 1) % nx) * ny + y))
            edges.append((i, x * ny + (y + 1) % ny))
    return edges


def lattice_edges_3d(nx, ny, nz):
    edges = []
    for x in range(nx):
        for y in range(ny):
            for z in range(nz):
                i = (x * ny + y) * nz + z
                edges.append((i, (((x + 1) % nx) * ny + y) * nz + z))
                edges.append((i, (x * ny + (y + 1) % ny) * nz + z))
                edges.append((i, (x * ny + y) * nz + (z + 1) % nz))
    return edges


def lattice_adj(n, edges, kappa=1.0):
    adj = [[] for _ in range(n)]
    for (i, j) in edges:
        adj[i].append((j, kappa, 0.0))
        adj[j].append((i, kappa, 0.0))
    return adj


def crystallization_order(phases, edges):
    """Fraction of edges with wrapped |dphi| <= 0.3 rad."""
    good = 0
    for (i, j) in edges:
        if abs(wrap(phases[j] - phases[i])) <= 0.3:
            good += 1
    return good / len(edges)


def run_crystallization(adj, edges, kappa, sigma, dt=0.1, T=15.0, seed=0):
    """Equilibrate from random phases at noise sigma; return the mean
    crystallization order over the last quarter of the run."""
    steps = int(T / dt)
    omega = [0.0] * len(adj)
    traj = run_trajectory(adj, omega, steps, dt, sigma, seed)
    tail = traj[3 * steps // 4:]
    return sum(crystallization_order(p, edges) for p in tail) / len(tail)


def sigma_star(sigmas, orders, target=0.50):
    """Sigma where order crosses target (linear interpolation). None if
    no crossing inside the sweep."""
    for a, b in zip(range(len(sigmas) - 1), range(1, len(sigmas))):
        o_a, o_b = orders[a], orders[b]
        if (o_a - target) * (o_b - target) <= 0.0 and o_a != o_b:
            f = (target - o_a) / (o_b - o_a)
            return sigmas[a] + f * (sigmas[b] - sigmas[a])
    return None


def calibrate_kappa(adj_builder, edges, sigma, target=0.80,
                    lo=0.1, hi=4.0, iters=6, dt=0.1, T=15.0, seed=0):
    """Bisection on kappa to hold `target` order at noise sigma.
    Returns (kappa, achieved order). Order is monotone in kappa."""
    def order_at(k):
        adj = adj_builder(k)
        return run_crystallization(adj, edges, k, sigma, dt, T, seed)
    o_lo = order_at(lo)
    o_hi = order_at(hi)
    if o_lo >= target:
        return lo, o_lo
    if o_hi <= target:
        return hi, o_hi
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        o_mid = order_at(mid)
        if o_mid < target:
            lo = mid
        else:
            hi = mid
    k = 0.5 * (lo + hi)
    return k, order_at(k)


# ----------------------------------------------------------------------
# External observers.
# ----------------------------------------------------------------------

def quantize(phases, bits):
    """Uniform quantization of phases to 2**bits bins; returns bin centres."""
    nb = 1 << bits
    out = []
    for p in phases:
        x = (p + math.pi) % TWO_PI
        b = int(x / TWO_PI * nb)
        if b >= nb:
            b = nb - 1
        out.append(-math.pi + (b + 0.5) * TWO_PI / nb)
    return out


def observe(phases, sites, bits, noise_sigma, rng):
    """External observation: noisy, quantized phases at the given sites."""
    obs = {}
    for i in sites:
        v = phases[i] + (rng.gauss(0.0, noise_sigma) if noise_sigma > 0.0
                         else 0.0)
        obs[i] = quantize([v], bits)[0]
    return obs


def estimate_d_from_obs(obs, n):
    """Estimate D = |mean exp(i phi)| from observed site values.
    Unobserved sites are treated as unknown and EXCLUDED (the observer
    knows it does not see them); the estimate is the order of the seen
    subset."""
    s = 0.0
    c = 0.0
    for v in obs.values():
        s += math.sin(v)
        c += math.cos(v)
    m = len(obs)
    return math.hypot(s / m, c / m)


def mixed_state(n, frac, seed, scatter_in=0.1, scatter_out=1.5):
    """A ring state with a contiguous ordered block of fraction `frac`
    and disordered remainder. Returns phases (target pattern = uniform)."""
    rng = random.Random(seed)
    block = int(round(frac * n))
    start = rng.randrange(n)
    phases = []
    for j in range(n):
        d = (j - start) % n
        s = scatter_in if d < block else scatter_out
        phases.append(rng.gauss(0.0, s))
    return phases


def pearson(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 0.0 or syy <= 0.0:
        return 0.0
    return sxy / math.sqrt(sxx * syy)
