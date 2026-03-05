"""
QSAR Cannabinoids - Inference Module

Provides a clean API for loading the trained SVR model and MinMaxScaler,
and performing pIC50 predictions from molecular descriptors.
"""

from pathlib import Path
from typing import Union

import numpy as np
from joblib import load


# Default paths relative to project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SCALER_PATH = PROJECT_ROOT / "model" / "min_max_scaler.pkl"
DEFAULT_MODEL_PATH = PROJECT_ROOT / "model" / "modelo_svr.pkl"

# Feature order as used during training (must match exactly)
FEATURE_NAMES = [
    "Mi",
    "PW4",
    "VE2sign_D",
    "VE2_H2",
    "SpMAD_D_Dt",
    "MATS8i",
    "GGI10",
    "SpMax6_Bh_e",
    "SpMax6_Bh_i",
    "SpMin1_Bh_s",
    "SM14_EA",
    "CMBL",
    "TDB10p",
    "Mor10i",
    "P2v",
    "G1e",
    "E3e",
    "G2i",
    "HATS7u",
    "HATS5p",
    "HATS6p",
    "HATS2i",
    "R6p",
    "R8p_plus",
    "B04NN",
    "B06CN",
    "B06NCl",
    "B10OCl",
    "BLTF96",
]


class QSARPredictor:
    """
    Predictor for pIC50 of analgesic cannabinoids using the trained SVR model.
    """

    def __init__(
        self,
        scaler_path: Union[str, Path] = None,
        model_path: Union[str, Path] = None,
    ):
        """
        Initialize the predictor by loading the scaler and model.

        Parameters
        ----------
        scaler_path : str or Path, optional
            Path to the MinMaxScaler pickle file.
        model_path : str or Path, optional
            Path to the SVR model pickle file.
        """
        scaler_path = scaler_path or DEFAULT_SCALER_PATH
        model_path = model_path or DEFAULT_MODEL_PATH

        with open(scaler_path, "rb") as f:
            self.scaler = load(f)

        self.model = load(model_path)

    def _build_feature_vector(self, **kwargs) -> np.ndarray:
        """Build feature vector from keyword arguments in correct order."""
        values = []
        for name in FEATURE_NAMES:
            if name not in kwargs:
                raise ValueError(f"Missing required descriptor: {name}")
            values.append(kwargs[name])
        return np.array(values, dtype=np.float64)

    def predict(self, **descriptors) -> float:
        """
        Predict pIC50 from molecular descriptors.

        Parameters
        ----------
        **descriptors : float
            All 29 molecular descriptors as keyword arguments.
            Names must match FEATURE_NAMES.

        Returns
        -------
        float
            Predicted pIC50 value.
        """
        mol = self._build_feature_vector(**descriptors)
        mol_reshaped = mol.reshape(1, -1)
        X_norm = self.scaler.transform(mol_reshaped)
        return float(self.model.predict(X_norm)[0])

    def predict_from_array(self, values: np.ndarray) -> float:
        """
        Predict pIC50 from a 1D array of descriptor values (in correct order).

        Parameters
        ----------
        values : np.ndarray
            Array of 29 descriptor values in FEATURE_NAMES order.

        Returns
        -------
        float
            Predicted pIC50 value.
        """
        if len(values) != len(FEATURE_NAMES):
            raise ValueError(
                f"Expected {len(FEATURE_NAMES)} descriptors, got {len(values)}"
            )
        mol_reshaped = np.array(values, dtype=np.float64).reshape(1, -1)
        X_norm = self.scaler.transform(mol_reshaped)
        return float(self.model.predict(X_norm)[0])


def get_sample_descriptors() -> dict:
    """
    Return a sample set of descriptors for testing (expected pIC50 ≈ 6.119).

    Returns
    -------
    dict
        Dictionary of descriptor name -> value.
    """
    return {
        "Mi": 1.1188918367346898,
        "PW4": 0.19440626710307102,
        "VE2sign_D": 0.0134685887641352,
        "VE2_H2": 0.140540990109887,
        "SpMAD_D_Dt": 1.3818377046211399,
        "MATS8i": -0.0417503320657946,
        "GGI10": 0.0942781348841955,
        "SpMax6_Bh_e": 3.1309995196466405,
        "SpMax6_Bh_i": 3.18350697139256,
        "SpMin1_Bh_s": 1.40002705864332,
        "SM14_EA": 16.9241076145964,
        "CMBL": 1.7169999999999999,
        "TDB10p": 2.6945278277541695,
        "Mor10i": 0.9544961788938672,
        "P2v": 0.33131982244998304,
        "G1e": 0.151178210921776,
        "E3e": 0.3686584226300129,
        "G2i": 0.151178210921776,
        "HATS7u": 0.314056018792278,
        "HATS5p": 0.161778521268816,
        "HATS6p": 0.169841832790505,
        "HATS2i": 0.387781446405401,
        "R6p": 0.49189146679576,
        "R8p_plus": 0.0208351187129494,
        "B04NN": 1,
        "B06CN": 1,
        "B06NCl": 0,
        "B10OCl": 0,
        "BLTF96": -3.8712693588025298,
    }
