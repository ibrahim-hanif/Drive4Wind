# Defining error functions for time series data comparison or fitting (regression)
# references:
# - 1. https://towardsdatascience.com/time-series-forecast-error-metrics-you-should-know-cc88b8c67f27/
# - 2. https://medium.com/@injure21/time-series-forecasting-metrics-a-practical-guide-72bba61fc2da

import numpy as np

def error( yPred, yTrue ):
    return ( (yPred-yTrue) / yTrue )

def absError( yPred, yTrue ):
    "Absolute Error"
    return np.abs( error(yPred, yTrue) )

def mapError( yPred, yTrue ):
    "Mean Absolute Percentage Error"
    N = len(yTrue)
    return np.sum( absError(yPred, yTrue)*1e2 )/N

def rmsError( yPred, yTrue ):
    "Root Mean Square Error"
    N = len(yTrue)
    return np.sqrt( np.sum((yPred-yTrue)**2)/N )

def relError( yPred, yTrue ):
    "Relative Percentage Error: preserves the sign of the error"
    N = len(yTrue)
    return np.sum( error(yPred,yTrue)*1e2 )/N

def absError_thresholded(yPred, yTrue, threshold=1e-3):
    """
    TODO
    Pointwise absolute relative error.
    Values with reference magnitude below threshold
    times the maximum reference magnitude are excluded.
    """
    yPred = np.asarray(yPred, dtype=float)
    yTrue = np.asarray(yTrue, dtype=float)

    eps = threshold * np.max(np.abs(yTrue))

    err = np.full_like(yTrue, np.nan)

    mask = (
        np.isfinite(yPred)
        & np.isfinite(yTrue)
        & (np.abs(yTrue) > eps)
    )

    err[mask] = np.abs(
        (yPred[mask] - yTrue[mask]) / yTrue[mask]
    )

    return err