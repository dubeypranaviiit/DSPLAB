# -*- coding: utf-8 -*-
def circular_convolution(x, h):
    """
    Compute circular convolution of two input sequences x and h.
    If lengths differ, both are zero-padded to length N = max(len(x), len(h)).
    """
    n1 = len(x)
    n2 = len(h)

    if n1 == 0 or n2 == 0:
        return []

    N = max(n1, n2)

    # Zero padding
    x_pad = x + [0] * (N - n1)
    h_pad = h + [0] * (N - n2)

    y = [0] * N

    # Circular convolution
    for n in range(N):
        acc = 0
        for k in range(N):
            idx = (n - k) % N
            acc += x_pad[k] * h_pad[idx]
        y[n] = acc

    return y


if __name__ == "__main__":
    x = [1, 2, 3, 4]
    h = [2, 1, 2]

    y = circular_convolution(x, h)

    print("x =", x)
    print("h =", h)
    print("circular convolution =", y)