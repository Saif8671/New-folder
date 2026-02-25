import torch

from src.models.lstm_gesture_model import GestureLSTM


def test_lstm_forward_shape():
    model = GestureLSTM(num_classes=4)
    x = torch.randn(2, 30, 63)
    y = model(x)
    assert tuple(y.shape) == (2, 4)
