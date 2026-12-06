from torch import Tensor, rand


def main() -> None:

    T: Tensor = rand(24)

    T = T.reshape(2, 12)

    print(T)


main()
