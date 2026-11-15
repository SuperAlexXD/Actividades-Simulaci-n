import random
from core.base_sim import BaseSimulation

class PiSimulation(BaseSimulation):
    def setup(self, n, seed):
        self.n = n
        random.seed(seed)

    def run_logic(self):
        hits = 0
        for _ in range(self.n):
            x = random.uniform(-1, 1)
            y = random.uniform(-1, 1)
            if (x**2 + y**2) <= 1:
                hits += 1
        return hits