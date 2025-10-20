import torch
from torch import nn
from torch.nn.functional import relu


class FFN(nn.Module):
    def __init__(self, d_model: int, d_ff: int) -> None:
        super().__init__()


    def forward(self, x: torch.Tensor) -> torch.Tensor:

