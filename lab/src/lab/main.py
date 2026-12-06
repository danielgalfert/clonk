from torch import Tensor
from torch import rand


def main() -> None:

    T: Tensor = rand(24)

    T.reshape(2, 12)

    print(T)


main()
