from concurrent.futures import ThreadPoolExecutor

import numpy as np
import numpy.testing as npt

from cesium.features import lomb_scargle
from cesium.features.tests.util import irregular_periodic

N_SERIES = 16
N_THREADS = 8


def _series(seed):
    freqs = np.array([5.3 + 0.1 * seed, 0.0, 0.0])
    amplitudes = np.zeros((3, 4))
    amplitudes[0, :] = [8, 4, 2, 1]
    return irregular_periodic(freqs, amplitudes, phase=0.1, seed=seed, size=201)


def _fit(seed):
    t, m, e = _series(seed)
    model = lomb_scargle.lomb_scargle_model(t, m, e, nharm=4, nfreq=2)
    return [
        (fit["freq"], fit["psd"], fit["lambda"], fit["trace"])
        for fit in model["freq_fits"]
    ]


def test_lomb_scargle_concurrent():
    """Concurrent Lomb-Scargle fits match serial fits."""
    seeds = list(range(N_SERIES)) * 2
    expected = [_fit(s) for s in seeds]
    with ThreadPoolExecutor(max_workers=N_THREADS) as pool:
        results = list(pool.map(_fit, seeds))
    for got, want in zip(results, expected):
        npt.assert_array_equal(np.asarray(got), np.asarray(want))
