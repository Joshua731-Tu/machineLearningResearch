import torch
import torch.nn as nn

class AbsorbanceNN(nn.Module):
    def __init__(self):
        super(AbsorbanceNN, self).__init__()
        self.model = nn.Sequential(
            nn.Linear(1, 32),   # Input: thickness
            nn.ReLU(),
            nn.Linear(32, 32),
            nn.ReLU(),
            nn.Linear(32, 1)    # Output: absorbance
        )

    def forward(self, x):
        return self.model(x)
