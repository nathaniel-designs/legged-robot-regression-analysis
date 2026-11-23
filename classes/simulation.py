from dataclasses import dataclass, field
import pandas as pd

@dataclass
class Simulation():
    robot: Go1
    
    def run(self):
        self.go1.environment = 