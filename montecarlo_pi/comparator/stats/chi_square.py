from scipy import stats
from stats.base_test import StatTest

class ChiSquareTest(StatTest):
    def compare(self, data_py, data_java):
        # Tabla de contingencia [Hits, Misses] para ambos lenguajes
        table = [
            [data_py['Hits'], data_py['Misses']],
            [data_java['Hits'], data_java['Misses']]
        ]
        # Prueba de Chi-Cuadrado
        stat, p_value, dof, expected = stats.chi2_contingency(table)
        return p_value