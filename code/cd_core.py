#!/usr/bin/env python3
"""Core model for "Survival of contrast, orientational order and topology of chiral adsorption domains under
surface transport and finite-resolution measurement".

Lattice conventions: square lattice with unit site spacing a = 1, periodic boundaries unless stated, L x L sites.
Fourier conventions: X(k) = sum_r x(r) exp(-i k.r) (numpy fft2); the spectrum S(k) = |X(k)|^2 / N so that white noise of
variance s^2 has S = s^2 and sum_k S(k) / N = variance.
"""
import numpy as np
from scipy import ndimage, special
from sklearn.metrics import average_precision_score

KB = 8.617333e-5            # eV/K
TEMP = 298.0
KT = KB * TEMP              # 25.68 meV
C2 = 2.0 * KT               # tanh argument scale for a two-state site
L = 128
N = L * L
E_A = float(np.tanh(0.030 / C2))     # selective site, Delta E = 30 meV -> e_a = 0.526

_k = 2 * np.pi * np.fft.fftfreq(L)
KX, KY = np.meshgrid(_k, _k, indexing="ij")
K2 = KX ** 2 + KY ** 2                              # continuum |k|^2 on the lattice grid
LAM = np.sin(KX / 2) ** 2 + np.sin(KY / 2) ** 2     # lattice Laplacian symbol / 4 ... (4 LAM -> |k|^2 as k -> 0)
KMAG = np.sqrt(K2)
NZ = K2 > 0                                         # all k except k = 0
DX = np.array([1, -1, 0, 0])
DY = np.array([0, 0, 1, -1])


# ----------------------------------------------------------------------------------------------------------- transfer
def H_exp(ell):
    """Exact lattice transfer function of the screened-Poisson (exponential residence time) kernel:
    steady state of d rho/dt = D Lap rho - rho/tau + s, with ell^2 = D tau. Continuum limit 1/(1 + ell^2 k^2)."""
    return 1.0 / (1.0 + 4.0 * ell ** 2 * LAM)


def H_fixed(ell, ph=0.5):
    """Endpoint kernel of a lazy random walk of fixed lifetime tau = 4 ell^2 / ph steps (hop probability ph):
    continuum limit exp(-ell^2 k^2), a Gaussian of the same mean-square displacement 4 ell^2 as H_exp."""
    tau = int(round(4 * ell ** 2 / ph))
    return (1.0 - ph * LAM) ** tau


def H_gauss(s):
    """Gaussian point-spread function of rms width s per axis."""
    return np.exp(-0.5 * s ** 2 * K2)


F_BOX3 = ((1 + 2 * np.cos(KX)) / 3) * ((1 + 2 * np.cos(KY)) / 3)


def apply(x, H):
    return np.real(np.fft.ifft2(np.fft.fft2(x) * H))


def kernel_center(H):
    """Real-space weight of the kernel at its own site: K(0) = mean_k H(k)."""
    return float(np.mean(H))


# ----------------------------------------------------------------------------------------------------------- surfaces
def field(xi, rng, n=L):
    w = rng.standard_normal((n, n))
    return w if xi == 0 else ndimage.gaussian_filter(w, xi, mode="wrap")


def islands(xi, phi, rng, n=L):
    """Exactly round(phi n^2) selective sites at the top of a correlated Gaussian field: compact islands."""
    f = field(xi, rng, n).ravel()
    m = int(round(phi * f.size))
    c = np.zeros(f.size)
    c[np.argsort(f)[-m:]] = 1.0
    return c.reshape(n, n)


def network(xi, phi, rng, n=L):
    """Exactly round(phi n^2) selective sites in the band around the zero level set of a correlated field:
    a connected network of ribbons enclosing nonselective holes (same site count as islands)."""
    f = field(xi, rng, n)
    f = np.abs(f / f.std()).ravel()
    m = int(round(phi * f.size))
    c = np.zeros(f.size)
    c[np.argsort(f)[:m]] = 1.0
    return c.reshape(n, n)


def signed_domains(xi, rng, n=L):
    """Racemic surface: exactly half the sites +1, half -1, arranged by a correlated field."""
    f = field(xi, rng, n).ravel()
    s = -np.ones(f.size)
    s[np.argsort(f)[f.size // 2:]] = 1.0
    return s.reshape(n, n)


# independent generators (used only for the frozen test)
def step_lines(w, bunch, rng, n=L, meander=0.15):
    """Vicinal surface: steps run along y; every step-edge site is selective (phi = 1/w). Steps are either uniformly
    spaced (bunch = 1) or grouped in bunches of `bunch` steps two sites apart, with the same mean density.
    Each step meanders by +-1 site per row with probability `meander`."""
    nsteps = n // w
    if bunch == 1:
        x0 = np.arange(nsteps) * w
    else:
        groups = nsteps // bunch
        period = n // groups
        x0 = np.concatenate([g * period + 2 * np.arange(bunch) for g in range(groups)])
    x0 = (x0 + rng.integers(n)) % n
    c = np.zeros((n, n))
    off = np.zeros(len(x0), dtype=int)
    for y in range(n):
        mv = rng.random(len(x0)) < meander
        off[mv] += rng.choice([-1, 1], size=mv.sum())
        c[(x0 + off) % n, y] = 1.0
    return c


def voronoi_grains(ngrains, phi, rng, n=L):
    """Polycrystalline surface: Voronoi grains (periodic), a random subset of grains is selective; phi is the target
    fraction (realized fraction varies with grain sizes)."""
    pts = rng.random((ngrains, 2)) * n
    gx, gy = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    best = np.full((n, n), np.inf)
    lab = np.zeros((n, n), dtype=int)
    for g, (px, py) in enumerate(pts):
        dx = np.abs(gx - px); dx = np.minimum(dx, n - dx)
        dy = np.abs(gy - py); dy = np.minimum(dy, n - dy)
        d = dx * dx + dy * dy
        m = d < best
        best[m] = d[m]
        lab[m] = g
    sel = rng.random(ngrains) < phi
    return sel[lab].astype(float)


def ising_domains(sweeps, rng, n=L, temp=1.5):
    """Coarsening Ising domains: random start, Metropolis at T = 1.5 J/k_B (below T_c = 2.269) for `sweeps` sweeps,
    checkerboard updates; selective = up spins (fraction near 0.5)."""
    s = rng.choice([-1.0, 1.0], size=(n, n))
    gx, gy = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    masks = [((gx + gy) % 2 == p) for p in (0, 1)]
    for _ in range(sweeps):
        for m in masks:
            h = np.roll(s, 1, 0) + np.roll(s, -1, 0) + np.roll(s, 1, 1) + np.roll(s, -1, 1)
            dE = 2 * s * h
            acc = (dE <= 0) | (rng.random((n, n)) < np.exp(-np.clip(dE, 0, None) / temp))
            s = np.where(m & acc, -s, s)
    return (s > 0).astype(float)


# ----------------------------------------------------------------------------------------------------------- spectra
def spectrum(x):
    xm = x - x.mean()
    return np.abs(np.fft.fft2(xm)) ** 2 / x.size


def radial(S, nb=48):
    edges = np.linspace(0, np.pi * np.sqrt(2), nb + 1)
    idx = np.digitize(KMAG.ravel(), edges) - 1
    out = np.full(nb, np.nan)
    for b in range(nb):
        m = idx == b
        if m.any():
            out[b] = S.ravel()[m].mean()
    return 0.5 * (edges[1:] + edges[:-1]), out


def corr_length(c):
    """1/e decay length of the normalized, radially averaged autocorrelation of a site map."""
    S = spectrum(c)
    acf = np.real(np.fft.ifft2(S))
    acf /= acf[0, 0]
    r = np.sqrt(np.minimum(np.arange(L), L - np.arange(L))[:, None] ** 2 +
                np.minimum(np.arange(L), L - np.arange(L))[None, :] ** 2)
    rb = np.arange(0, 40)
    prof = np.array([acf[(r >= a - 0.5) & (r < a + 0.5)].mean() for a in rb])
    j = np.argmax(prof < np.exp(-1))
    if j == 0:
        return 0.0
    return float(rb[j - 1] + (prof[j - 1] - np.exp(-1)) / (prof[j - 1] - prof[j]))


def corr2_theory(S, H, sig2, F):
    """Expected squared correlation between the filtered measurement F*(H*x + noise) and x, for any real filter F."""
    num = (S * H * F)[NZ].sum() ** 2
    den = S[NZ].sum() * ((S * H ** 2 + sig2) * F ** 2)[NZ].sum()
    return float(num / den) if den > 0 else 0.0


def wiener(S, H, sig2):
    return S * H / (S * H ** 2 + sig2)


def rho2_wiener(S, H, sig2):
    """Fraction of the contrast variance recoverable by the best linear shift-invariant estimator (exact for any
    stationary field, because the linear MMSE depends on second moments only)."""
    return float((S ** 2 * H ** 2 / (S * H ** 2 + sig2))[NZ].sum() / S[NZ].sum())


def info_bits(S, H, sig2):
    """Gaussian-channel mutual information per site (bits) between the arrangement and the measurement, excluding
    k = 0 (the global mean). For a fixed input spectrum this is an upper bound for any non-Gaussian input."""
    return float(0.5 * np.log2(1 + S * H ** 2 / sig2)[NZ].sum() / S.size)


def corr2(a, b):
    a = a.ravel() - a.mean(); b = b.ravel() - b.mean()
    return float((a @ b) ** 2 / ((a @ a) * (b @ b)))


def ap(c, score):
    return float(average_precision_score(c.ravel() > 0.5, score.ravel()))


# ----------------------------------------------------------------------------------------------------------- filters
def bilateral(m, sig_r, sig_v, rad=2):
    num = np.zeros_like(m); den = np.zeros_like(m)
    for dx in range(-rad, rad + 1):
        for dy in range(-rad, rad + 1):
            sh = np.roll(np.roll(m, dx, 0), dy, 1)
            w = np.exp(-(dx * dx + dy * dy) / (2 * sig_r ** 2) - (sh - m) ** 2 / (2 * sig_v ** 2))
            num += w * sh; den += w
    return num / den


def plugin_spectra(m, m_repeat, smooth_bins):
    """Data-only estimates: noise variance from a repeat scan, signal spectrum from the smoothed periodogram."""
    sig2 = float(np.var(m - m_repeat) / 2)
    Sm = ndimage.gaussian_filter(spectrum(m), smooth_bins, mode="wrap")
    Sy = np.clip(Sm - sig2, 0, None)
    return sig2, Sm, Sy


def plugin_wiener(m, m_repeat, smooth_bins):
    sig2, Sm, Sy = plugin_spectra(m, m_repeat, smooth_bins)
    F = np.clip(1 - sig2 / np.maximum(Sm, 1e-30), 0, 1)
    return apply(m, F), sig2


def rule_gauss(m, m_repeat, smooth_bins, grid):
    """Spectral rule: pick the Gaussian smoothing width that maximizes the predicted squared correlation, using only
    the data-estimated signal spectrum and noise level (s = 0 means: do not smooth)."""
    sig2, Sm, Sy = plugin_spectra(m, m_repeat, smooth_bins)
    pred = [corr2_theory(Sy, np.ones_like(Sy), sig2, H_gauss(s)) for s in grid]
    s = grid[int(np.argmax(pred))]
    return (apply(m, H_gauss(s)) if s > 0 else m), s, pred


# ----------------------------------------------------------------------------------------------------------- KMC
def kmc_population(e, ell, M, T, rng, ph=0.5, burn_tau=6):
    """Kinetic Monte Carlo of the nonequilibrium steady state: molecules adsorb at uniformly random sites, where the
    site selects their handedness (label +1 with probability (1 + e_i)/2), then hop to nearest neighbours with
    probability ph per step without further selection, and desorb with probability pd per step (exponential
    residence time). Returns the time-averaged local ee of the adsorbed population and the occupancy."""
    n = e.shape[0]; NN = n * n
    pd = ph / (4 * ell ** 2 + ph)
    ef = e.ravel()

    def born(k):
        p = rng.integers(NN, size=k)
        return p, np.where(rng.random(k) < (1 + ef[p]) / 2, 1.0, -1.0)

    pos, lab = born(M)
    accw = np.zeros(NN); accn = np.zeros(NN)
    burn = int(burn_tau / pd)
    for t in range(burn + T):
        if t >= burn:
            accw += np.bincount(pos, weights=lab, minlength=NN)
            accn += np.bincount(pos, minlength=NN)
        die = rng.random(M) < pd
        k = int(die.sum())
        if k:
            pos[die], lab[die] = born(k)
        hop = (~die) & (rng.random(M) < ph)
        h = np.flatnonzero(hop)
        d = rng.integers(4, size=h.size)
        x, y = np.divmod(pos[h], n)
        pos[h] = ((x + DX[d]) % n) * n + (y + DY[d]) % n
    return (accw / accn).reshape(n, n), accn.reshape(n, n)


def kmc_endpoint_fixed(e, ell, total, rng, ph=0.5, batch=2_000_000):
    """Fixed residence time tau = 4 ell^2/ph steps; the observable is the handedness of molecules at the site where they
    leave (react or desorb). Returns the local ee of the released molecules."""
    n = e.shape[0]; NN = n * n
    tau = int(round(4 * ell ** 2 / ph))
    ef = e.ravel()
    accw = np.zeros(NN); accn = np.zeros(NN)
    done = 0
    while done < total:
        B = min(batch, total - done)
        p = rng.integers(NN, size=B)
        lab = np.where(rng.random(B) < (1 + ef[p]) / 2, 1.0, -1.0)
        x, y = np.divmod(p, n)
        for _ in range(tau):
            hop = rng.random(B) < ph
            d = rng.integers(4, size=B)
            x = np.where(hop, (x + DX[d]) % n, x)
            y = np.where(hop, (y + DY[d]) % n, y)
        q = x * n + y
        accw += np.bincount(q, weights=lab, minlength=NN)
        accn += np.bincount(q, minlength=NN)
        done += B
    return (accw / accn).reshape(n, n), accn.reshape(n, n)


# ----------------------------------------------------------------------------------------------------------- orientation
def A2(kappa):
    return special.i1e(kappa) / special.i0e(kappa)


def kappa_from_R(R):
    """Invert A_2(kappa) = R (von Mises, d = 2) by bisection on a log grid; vectorized."""
    R = np.clip(np.asarray(R, float), 1e-9, 0.999999)
    lo = np.full(R.shape, 1e-9); hi = np.full(R.shape, 1e6)
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        big = A2(mid) > R
        hi = np.where(big, mid, hi); lo = np.where(big, lo, mid)
    return np.sqrt(lo * hi)


def order_information(R):
    """Information in the local order (nats per molecule): entropy of the uniform circle minus the entropy of the
    von Mises distribution with mean resultant length R. A statistical, not a thermodynamic, entropy."""
    k = kappa_from_R(R)
    S_vm = np.log(2 * np.pi * special.i0e(k)) + k - k * A2(k)
    return np.log(2 * np.pi) - S_vm


def local_mean(z, rad):
    """Mean of a complex field over a (2 rad + 1)^2 window (open boundaries, nearest-edge padding)."""
    if rad == 0:
        return z.copy()
    size = 2 * rad + 1
    return (ndimage.uniform_filter(z.real, size, mode="nearest") +
            1j * ndimage.uniform_filter(z.imag, size, mode="nearest"))


def plaquette_winding(psi):
    """Winding of the angle field psi around every elementary plaquette, in units of 2 pi (integers)."""
    def wrap(a):
        return (a + np.pi) % (2 * np.pi) - np.pi
    a = psi[:-1, :-1]; b = psi[1:, :-1]; c = psi[1:, 1:]; d = psi[:-1, 1:]
    w = wrap(b - a) + wrap(c - b) + wrap(d - c) + wrap(a - d)
    return np.rint(w / (2 * np.pi)).astype(int)


# ----------------------------------------------------------------------------------------------------------- topology
def persistence_superlevel(f, periodic=True):
    """Cubical persistence of the superlevel-set filtration of f (computed as the sublevel filtration of -f).
    Returns dict dim -> array of (birth, death) in the original units (birth >= death), essential classes dropped."""
    import gudhi
    cc = gudhi.PeriodicCubicalComplex(top_dimensional_cells=-f, periodic_dimensions=[periodic, periodic])
    cc.compute_persistence()
    out = {}
    for dim in (0, 1):
        p = np.array(cc.persistence_intervals_in_dimension(dim)).reshape(-1, 2)
        p = p[np.isfinite(p[:, 1])]
        out[dim] = -p                      # back to superlevel values: (birth, death) with birth >= death
    return out


def bottleneck(D1, D2):
    """Bottleneck distance between two superlevel diagrams, evaluated in the sublevel coordinates of -f that GUDHI
    expects (birth <= death); the distance is unchanged by the sign flip."""
    import gudhi
    return float(gudhi.bottleneck_distance(-np.asarray(D1).reshape(-1, 2), -np.asarray(D2).reshape(-1, 2)))


def betti_curves(f, alphas):
    """beta_0 and beta_1 of the superlevel sets {f >= alpha} on the torus, from the persistence pairs (essential
    torus classes excluded, i.e. reduced counts)."""
    P = persistence_superlevel(f)
    b0 = np.array([np.sum((P[0][:, 0] >= a) & (P[0][:, 1] < a)) for a in alphas]) + (np.asarray(alphas) <= f.max())
    b1 = np.array([np.sum((P[1][:, 0] >= a) & (P[1][:, 1] < a)) for a in alphas])
    return b0, b1
