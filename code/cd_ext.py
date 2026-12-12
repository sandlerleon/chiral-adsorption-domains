#!/usr/bin/env python3
"""Extensions (v1.1): anisotropic transport, ribbon/channel geometries, a literature-anchored Au(110)-(1x2) case study,
a spectroscopic forward model with spectral identifiability and enhancement hotspots, and spatial matching of
topological features. Builds on cd_core (unchanged, so the frozen v1.0 test remains reproducible).
"""
import numpy as np
from scipy import ndimage

import cd_core as C

KB = C.KB


# ----------------------------------------------------------------------------------------------- k grids (any size)
def kgrid(n, dx=1.0, dy=1.0):
    kx = 2 * np.pi * np.fft.fftfreq(n, d=dx)
    ky = 2 * np.pi * np.fft.fftfreq(n, d=dy)
    return np.meshgrid(kx, ky, indexing="ij")


# ----------------------------------------------------------------------------------------------- anisotropic transport
def H_aniso(lx, ly, n=C.L):
    """Exact lattice transfer function for exponential residence with anisotropic hopping:
    1 / (1 + 4 (lx^2 sin^2(kx/2) + ly^2 sin^2(ky/2))); continuum 1 / (1 + tau (Dx kx^2 + Dy ky^2))."""
    KX, KY = kgrid(n)
    return 1.0 / (1.0 + 4.0 * (lx ** 2 * np.sin(KX / 2) ** 2 + ly ** 2 * np.sin(KY / 2) ** 2))


def H_gauss_n(s, n=C.L, dx=1.0):
    KX, KY = kgrid(n, dx, dx)
    return np.exp(-0.5 * s ** 2 * (KX ** 2 + KY ** 2))


def kmc_aniso(e, lx, ly, M, T, rng, burn_tau=6):
    """Entry-selection KMC with anisotropic hopping. Per step a molecule leaves with probability pd, otherwise hops
    along x with probability px or along y with probability py (px + py = 1/2). Exact lattice transfer function
    H_aniso(lx, ly) when pd/(1 - pd) = 1/(4 (lx^2 + ly^2)), px = 2 lx^2 pd/(1 - pd), py = 2 ly^2 pd/(1 - pd)."""
    n = e.shape[0]; NN = n * n
    r = 0.25 / (lx ** 2 + ly ** 2)
    pd = r / (1 + r)
    px, py = 2 * lx ** 2 * r, 2 * ly ** 2 * r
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
        u = rng.random(M)
        sgn = np.where(rng.random(M) < 0.5, 1, -1)
        x, y = np.divmod(pos, n)
        hx = (~die) & (u < px)
        hy = (~die) & (u >= px) & (u < px + py)
        x = np.where(hx, (x + sgn) % n, x)
        y = np.where(hy, (y + sgn) % n, y)
        pos = x * n + y
    return (accw / accn).reshape(n, n), accn.reshape(n, n)


# ----------------------------------------------------------------------------------------------- ribbon geometries
def ribbons(w, p, rng, n=C.L, along="x", missing=0.0):
    """Periodic selective ribbons of width w and period p (w/p = fill factor), running along x (constant in x,
    periodic in y) or along y. A random offset; optionally a fraction of ribbons missing (fabrication defects)."""
    off = int(rng.integers(p))
    y = (np.arange(n) + off) % p
    prof = (y < w).astype(float)
    if missing > 0:
        nr = n // p
        rid = ((np.arange(n) + off) // p) % nr        # ribbon index of every row (periodic)
        drop = rng.random(nr) < missing
        prof = prof * (~drop[rid])
    c = np.tile(prof, (n, 1))                 # c[x, y]: varies along y -> ribbons run along x
    return c if along == "x" else c.T


def Q1(p, lperp, s):
    """Continuum retention of the fundamental ribbon mode (k = 2 pi/p across the ribbons) after exponential-residence
    transport (transverse length lperp) and a Gaussian PSF (rms s)."""
    k = 2 * np.pi / p
    return np.exp(-0.5 * s ** 2 * k ** 2) / (1 + lperp ** 2 * k ** 2)


def p_min(lperp, s, q=0.5):
    """Smallest period whose fundamental mode keeps at least a fraction q (bisection on Q1)."""
    lo, hi = 1e-3, 1e4
    for _ in range(200):
        mid = np.sqrt(lo * hi)
        if Q1(mid, lperp, s) >= q:
            hi = mid
        else:
            lo = mid
    return hi


# ----------------------------------------------------------------------------------------------- Au(110) case study
AU_A = 0.4078                     # nm, fcc Au lattice constant
A_PAR = AU_A / np.sqrt(2)         # 0.288 nm, spacing along the [1-10] troughs
A_PERP = 2 * AU_A                 # 0.816 nm, trough spacing of the (1x2) missing-row surface
NU = 1e13                         # s^-1, assumed attempt frequency (order of magnitude)


def residence_H(Dx, Dy, tau, tobs, KX, KY):
    """Eq. (6) for a population deposited at a constant rate during tobs and lost with lifetime tau: residence-age
    weights proportional to exp(-t/tau) on [0, tobs]."""
    a = 1.0 / tau
    b = Dx * KX ** 2 + Dy * KY ** 2
    T = tobs
    num = -np.expm1(-(a + b) * T) / (a + b)
    den = -np.expm1(-a * T) / a
    return num / den


def mean_age(tau, tobs):
    a = 1.0 / tau
    x = a * tobs
    if x < 1e-8:
        return tobs / 2
    if x > 700:
        return tau
    return tau - tobs / np.expm1(x)


def au110_lengths(E_diff, E_des, T, tobs, A_D):
    """Transport lengths (nm) along and across the troughs: D_par = nu a_par^2 exp(-E_diff/kT), D_perp = D_par/A_D,
    tau = exp(E_des/kT)/nu; ell^2 = D <t> with <t> the mean residence age."""
    kT = KB * T
    D_par = NU * A_PAR ** 2 * np.exp(-E_diff / kT)          # nm^2/s
    tau = np.exp(min(E_des / kT, 700.0)) / NU
    t = mean_age(tau, tobs)
    return np.sqrt(D_par * t), np.sqrt(D_par / A_D * t), tau


def e_diff_critical(T, tobs, xi_nm, A_D=1.0):
    """Hopping barrier at which the transverse transport length equals xi (desorption negligible, <t> = tobs/2)."""
    kT = KB * T
    return kT * np.log(NU * A_PAR ** 2 * tobs / (2 * A_D * xi_nm ** 2))


# ----------------------------------------------------------------------------------------------- spectroscopy
def lorentz(w, w0, g):
    return (g / np.pi) / ((w - w0) ** 2 + g ** 2)


def band_pair(nw, delta, gamma, w0=None):
    w = np.arange(nw, dtype=float)
    w0 = (nw - 1) / 2 if w0 is None else w0
    return w, lorentz(w, w0 - delta / 2, gamma), lorentz(w, w0 + delta / 2, gamma)


def sminus_norm2_theory(delta, gamma):
    """Continuum ||S_-||^2 for area-normalized Lorentzians (HWHM gamma) split by delta:
    (1/(4 pi gamma)) delta^2/(delta^2 + 4 gamma^2)."""
    return (1 / (4 * np.pi * gamma)) * delta ** 2 / (delta ** 2 + 4 * gamma ** 2)


def hotspot_field(cv, xi_g, rng, n=C.L):
    """Positive enhancement field with mean 1 and coefficient of variation cv (log-normal, correlation scale xi_g)."""
    if cv == 0:
        return np.ones((n, n))
    g = ndimage.gaussian_filter(rng.standard_normal((n, n)), xi_g, mode="wrap")
    g = (g - g.mean()) / g.std()
    s2 = np.log(1 + cv ** 2)
    return np.exp(np.sqrt(s2) * g - s2 / 2)


def unmix(I, SL, SD):
    """Per-pixel least squares in the (S_+, S_-) basis; returns coefficient maps (c_plus, c_minus) such that
    I ~ c_plus S_+ + c_minus S_- with S_+- = (S_L +- S_D)/2. Uses the pseudo-inverse (S_- = 0 is allowed)."""
    A = np.vstack([(SL + SD) / 2, (SL - SD) / 2]).T
    P = np.linalg.pinv(A)
    c = np.tensordot(I, P.T, axes=([2], [0]))
    return c[..., 0], c[..., 1]


# ----------------------------------------------------------------------------------------------- spatial topology matching
def label_periodic(mask):
    lab, n = ndimage.label(mask)
    if n == 0:
        return lab, 0
    parent = np.arange(n + 1)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for a_, b_ in ((lab[0, :], lab[-1, :]), (lab[:, 0], lab[:, -1])):
        for u, v in zip(a_, b_):
            if u and v:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
    roots = np.array([find(i) for i in range(n + 1)])
    uniq, new = np.unique(roots[1:], return_inverse=True)
    out = np.zeros_like(lab)
    m = lab > 0
    out[m] = new[lab[m] - 1] + 1
    return out, len(uniq)


def match_components(true_mask, est_mask, iou=0.5):
    """Component-level recall (fraction of true components with an estimate component of IoU >= iou) and precision
    (fraction of estimate components with a true partner of IoU >= iou); periodic labelling."""
    lt, nt = label_periodic(true_mask)
    le, ne = label_periodic(est_mask)
    if nt == 0 or ne == 0:
        return 0.0, 0.0, nt, ne
    both = (lt > 0) & (le > 0)
    inter = np.zeros((nt + 1, ne + 1))
    np.add.at(inter, (lt[both], le[both]), 1)
    at = np.bincount(lt.ravel(), minlength=nt + 1).astype(float)
    ae = np.bincount(le.ravel(), minlength=ne + 1).astype(float)
    union = at[:, None] + ae[None, :] - inter
    with np.errstate(invalid="ignore", divide="ignore"):
        J = np.where(union > 0, inter / union, 0)[1:, 1:]
    rec = float(np.mean(J.max(axis=1) >= iou))
    prec = float(np.mean(J.max(axis=0) >= iou))
    return rec, prec, nt, ne
