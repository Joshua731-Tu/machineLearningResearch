import torch

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
EPOCHS = 100
LEARNING_RATE = 0.01
INPUT_DIM = 1
HIDDEN_DIM = 16
