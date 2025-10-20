import numpy as np
import torch
from torch import nn


class AddPositionalEncoding(nn.Module):
    def __init__(
        self, d_model: int, max_len: int, device: torch.device = torch.device("cpu")
    ) -> None:
        super().__init__()

    def forward(self, x: torch.Tensor) -> torch.Tensor:

    def _get_positional_encoding(self, pos: int, i: int) -> float:

    def _initialize_weight(self) -> torch.Tensor:
