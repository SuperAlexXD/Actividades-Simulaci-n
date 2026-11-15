import time
from abc import ABC, abstractmethod

class BaseSimulation(ABC):
    def execute(self, n, seed):
        self.setup(n, seed)
        start = time.perf_counter()
        hits = self.run_logic()
        end = time.perf_counter()
        
        misses = n - hits
        pi_est = 4 * hits / n
        return {"N": n, "Pi": pi_est, "Time": end - start, "Hits": hits, "Misses": misses}

    @abstractmethod
    def setup(self, n, seed): pass

    @abstractmethod
    def run_logic(self): pass