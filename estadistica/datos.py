import pandas as pd
import seaborn as sns

class Datos:
    """
    Clase base que carga el dataset 'titanic' desde seaborn (pandas DataFrame).
    Permite obtener información general, columnas y vistas previas.
    """

    def __init__(self):
        """Constructor: carga automáticamente la data del Titanic."""
        self.data = self.cargar_datos()
        self.validar_datos()

    def cargar_datos(self):
        """Carga el dataset Titanic usando seaborn."""
        try:
            df = sns.load_dataset("titanic")
            print("✅ Datos del Titanic cargados correctamente.")
            return df
        except Exception as e:
            raise Exception(f"Error al cargar el dataset Titanic: {e}")

    def validar_datos(self):
        """Verifica que el DataFrame no esté vacío."""
        if self.data.empty:
            raise ValueError("El conjunto de datos está vacío.")
        else:
            print(f"✅ {len(self.data)} filas cargadas correctamente.")

    def mostrar_columnas(self):
        """Devuelve las columnas del dataset."""
        return list(self.data.columns)

    def obtener_datos(self, n=5):
        """Muestra las primeras n filas del dataset."""
        return self.data.head(n)

    def resumen_general(self):
        """Devuelve un resumen estadístico general."""
        return self.data.describe(include="all")
