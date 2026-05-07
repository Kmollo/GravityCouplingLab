"""Physical constants and default simulation parameters."""

G = 6.67430e-11

DEFAULT_C_VALUES = [1.0, 0.999999, 0.9999, 0.99, 0.9]
DEFAULT_ALPHA = 0.05
DEFAULT_PARAMS = {
    "m1": 1.0,
    "m2": 1.0,
    "r": 0.1,
    "noise_std": 1e-10,
    "trials": 10_000,
    "alpha": DEFAULT_ALPHA,
}
