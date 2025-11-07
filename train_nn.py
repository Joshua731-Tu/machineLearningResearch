import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt
from model_nn import AbsorbanceNN

def train_model(thicknesses, absorbances, epochs=500):
    X = torch.tensor(thicknesses, dtype=torch.float32).view(-1, 1)
    y = torch.tensor(absorbances, dtype=torch.float32).view(-1, 1)

    model = AbsorbanceNN()
    optimizer = optim.Adam(model.parameters(), lr=0.01)
    loss_fn = nn.MSELoss()

    for epoch in range(epochs):
        model.train()
        optimizer.zero_grad()
        predictions = model(X)
        loss = loss_fn(predictions, y)
        loss.backward()
        optimizer.step()

        if epoch % 50 == 0:
            print(f"Epoch {epoch}, Loss: {loss.item():.4f}")

    # Plot results
    model.eval()
    with torch.no_grad():
        pred = model(X)
    plt.scatter(X.numpy(), y.numpy(), label="True")
    plt.plot(X.numpy(), pred.numpy(), color="red", label="Predicted")
    plt.xlabel("PbSe Thickness")
    plt.ylabel("Absorbance")
    plt.title("NN Fit to PbSe Absorbance")
    plt.legend()
    plt.show()

    return model
