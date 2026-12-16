import torch
from torch import Tensor, tensor


def main() -> None:

    T: Tensor = tensor([i * 1.0 for i in range(24)], dtype=torch.float32)

    t: Tensor = T.reshape(2, 3, 4)

    T[10] = 100

    print(T)
    print(t)


if __name__ == "__main__":
    main()
