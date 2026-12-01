# cython: language_level=3, freethreading_compatible=True

cdef extern from "_lomb_scargle.h" nogil:
    void _lomb_scargle "lomb_scargle"(
        int numt, unsigned int numf, int nharm, int detrend_order,
        double psd[], double cn[], double wth[],
        double sinx[], double cosx[], double sinx_step[],
        double cosx_step[], double sinx_back[],
        double cosx_back[], double sinx_smallstep[],
        double cosx_smallstep[], double hat_matr[],
        double hat_hat[], double hat0[],
        double soln[], double chi0, double freq_zoom,
        double psdmin, double tone_control,
        double lambda0[], double lambda0_range[],
        double Tr[], int ifreq[])


def lomb_scargle(int numt, unsigned int numf, int nharm, int detrend_order,
                 double[::1] psd, double[::1] cn, wth,
                 double[::1] sinx, double[::1] cosx, double[::1] sinx_step,
                 double[::1] cosx_step, double[::1] sinx_back,
                 double[::1] cosx_back, double[::1] sinx_smallstep,
                 double[::1] cosx_smallstep, double[:, ::1] hat_matr,
                 double[:, ::1] hat_hat, double[:, ::1] hat0,
                 double[::1] soln, double chi0, double freq_zoom,
                 double psdmin, double tone_control,
                 lambda0, double[::1] lambda0_range, Tr, ifreq):
    """Run the Lomb-Scargle search on C-contiguous arrays.

    `wth` is a 1-D or 2-D float64 array. `lambda0`, `Tr`, and `ifreq` are
    0-d output arrays (float64, float64, and int32).
    """
    # reshape returns views, so the C code writes into the caller's arrays
    cdef double[::1] wth_ = wth.reshape(-1)
    cdef double[::1] lambda0_ = lambda0.reshape(1)
    cdef double[::1] Tr_ = Tr.reshape(1)
    cdef int[::1] ifreq_ = ifreq.reshape(1)

    with nogil:
        _lomb_scargle(numt, numf, nharm, detrend_order, &psd[0], &cn[0],
                      &wth_[0], &sinx[0], &cosx[0], &sinx_step[0],
                      &cosx_step[0], &sinx_back[0], &cosx_back[0],
                      &sinx_smallstep[0], &cosx_smallstep[0], &hat_matr[0, 0],
                      &hat_hat[0, 0], &hat0[0, 0],
                      &soln[0], chi0, freq_zoom, psdmin, tone_control,
                      &lambda0_[0], &lambda0_range[0], &Tr_[0], &ifreq_[0])
