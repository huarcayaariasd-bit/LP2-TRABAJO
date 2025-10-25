# estadistica/estadistico.py

import numpy as np
import pandas as pd
from scipy import stats

class Estadistico:
    """
    Clase para calcular medidas estadísticas básicas.
    Acepta datos tipo lista, numpy.array o pandas.Series.
    """

    def __init__(self, datos):
        if isinstance(datos, (list, np.ndarray)):
            self.datos = pd.Series(datos).dropna()
        elif isinstance(datos, pd.Series):
            self.datos = datos.dropna()
        else:
            raise TypeError("Los datos deben ser list, numpy.array o pandas.Series")

    def media(self):
        return float(self.datos.mean())

    def mediana(self):
        return float(self.datos.median())

    def moda(self):
        modo = self.datos.mode()
        return modo.tolist() if not modo.empty else None

    def varianza(self):
        return float(self.datos.var(ddof=1))

    def desviacion_estandar(self):
        return float(self.datos.std(ddof=1))