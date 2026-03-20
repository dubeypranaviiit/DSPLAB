import math
import cmath

def bit_reverse(n, bits):
    rev = 0
    for i in range(bits):
        if (n >> i) & 1:
            rev |= 1 << (bits - 1 - i)
    return rev


def fft_radix2_dit(x):
    N = len(x)
    stages = int(math.log2(N))

    # Bit-reversal permutation
    X = [0] * N
    for i in range(N):
        j = bit_reverse(i, stages)
        X[j] = complex(x[i])

    # FFT computation
    for s in range(1, stages + 1):
        m = 2 ** s
        wm = cmath.exp(-2j * math.pi / m)

        for k in range(0, N, m):
            w = 1
            for j in range(m // 2):
                t = w * X[k + j + m // 2]
                u = X[k + j]

                X[k + j] = u + t
                X[k + j + m // 2] = u - t

                w *= wm

    return X


# ----------- DFT (for verification) -----------
def dft(x):
    N = len(x)
    X = []
    for k in range(N):
        s = 0
        for n in range(N):
            s += x[n] * cmath.exp(-2j * math.pi * k * n / N)
        X.append(s)
    return X


# ----------- MAIN -----------
if __name__ == "__main__":
    x = [1, 2, 3, 4, 0, 0, 0, 0]  # N = 8

    fft_result = fft_radix2_dit(x)
    dft_result = dft(x)

    print("Input x =", x)

    print("\nFFT Result:")
    for val in fft_result:
        print(val)

    print("\nDFT Result (for verification):")
    for val in dft_result:
        print(val)