import numpy as np
import matplotlib.pyplot as plt


# ===================== IN KẾT QUẢ GỌN =====================
def clean(a, tol=1e-10):
    """Đưa các giá trị cực nhỏ (sai số dấu phẩy động) về 0."""
    a = np.array(a, dtype=complex)
    re = np.where(np.abs(a.real) < tol, 0.0, a.real)
    im = np.where(np.abs(a.imag) < tol, 0.0, a.imag)
    return re + 1j * im

def fmt(v):
    re, im = v.real + 0.0, v.imag + 0.0      # +0.0 để bỏ dấu -0
    if im == 0:
        return f"{re:g}"
    if re == 0:
        return f"{im:g}j"
    return f"{re:g}{im:+g}j"

def show(name, arr, digits=4):
    arr = np.round(clean(arr), digits)
    print(f"  {name:7s} = [" + ", ".join(fmt(v) for v in arr) + "]")


# ===================== FFT N ĐIỂM TỔNG QUÁT =====================
def fft_N(f, N, L=None, fs=None):
    """
    f  : hàm tín hiệu, nhận vào chỉ số mẫu n (mảng số nguyên)
    N  : số điểm FFT
    L  : độ dài tín hiệu (số mẫu khác 0).
         None -> lấy N mẫu của công thức (tín hiệu vô hạn / tuần hoàn)
         L < N -> tự thêm 0 cho đủ N (zero-padding)
         L > N -> chỉ lấy N mẫu đầu
    fs : tần số lấy mẫu (Hz).
         None -> tín hiệu rời rạc x[n], x = f(n)
         có fs -> tín hiệu liên tục x(t), lấy mẫu tại t = n/fs, x = f(t)
    """
    L = N if L is None else L
    n = np.arange(L)
    x = f(n) if fs is None else f(n / fs)
    x = np.asarray(x, dtype=float) * np.ones(L)   # để hàm hằng vẫn ra đủ L mẫu
    X = np.fft.fft(x, n=N)
    return n, x, X


def run(f, N_list, L=None, fs=None, title="", max_print=32):
    rows = len(N_list)
    fig, ax = plt.subplots(rows, 2, figsize=(10, 3 * rows), squeeze=False)
    if title:
        fig.suptitle(title)

    for row, N in enumerate(N_list):
        n, x, X = fft_N(f, N, L, fs)
        k = np.arange(N)

        if N <= max_print:                       # N lớn thì chỉ vẽ, không in
            print(f"N = {N}" + (f", L = {L}" if L else ""))
            show("x[n]", x)
            show("X[k]", X)
            show("|X[k]|", np.abs(X))
            print()

        # Tín hiệu (sau khi đã thêm 0 nếu có) để thấy đúng thứ FFT nhìn thấy
        x_used = np.zeros(N)
        m = min(N, len(x))
        x_used[:m] = x[:m]
        ax[row, 0].stem(np.arange(N), x_used)
        ax[row, 0].set_title(f"x[n] dùng cho FFT, N = {N}")
        ax[row, 0].set_xlabel("n")

        # Phổ
        if fs is None:
            ax[row, 1].stem(k, np.abs(X))
            ax[row, 1].set_xlabel("k  (ω = 2πk/N)")
        else:
            ax[row, 1].stem(k * fs / N, np.abs(X))
            ax[row, 1].set_xlabel("f (Hz)")
        ax[row, 1].set_title(f"|X[k]|, N = {N}")

    plt.tight_layout()
    plt.show()


# ===================== CHỈ CẦN SỬA PHẦN NÀY =====================
if __name__ == "__main__":
    # 1) Tín hiệu rời rạc tuần hoàn: x[n] = cos(pi*n/4)
    run(lambda n: np.cos(np.pi * n / 4), N_list=[4],
        title="x[n] = cos(πn/4)")