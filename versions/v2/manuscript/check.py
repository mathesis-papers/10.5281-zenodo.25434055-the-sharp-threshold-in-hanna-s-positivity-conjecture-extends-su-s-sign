"""Exact checks for the coefficients in OEIS A281186."""

import hashlib
from fractions import Fraction
from math import factorial


OEIS = (
    1, 3, 15, 132, 1485, 22248, 389259, 8252280, 195922881, 5374450440,
    161160732999, 5426241074712, 196597702744245, 7846633439714088,
    333286781355259875, 15383602537188087672, 749475751265692473321,
    39275782157858062883400, 2158712482065435156322719,
    126614778653174063332276440,
)


def polynomial_constants(last):
    row = [1]
    constants = [1]
    for degree in range(last):
        padded = [0, *row, 0, 0]
        row = [
            (5 - degree + 3 * index) * padded[index + 1]
            + (5 * degree + 8) * padded[index]
            + 3 * (index + 1) * padded[index + 2]
            for index in range(degree + 2)
        ]
        constants.append(row[0])
    return constants


def inversion_residue(degree, prime):
    last = degree - 1
    get_inverse = lambda number: pow(number, -1, prime)
    inverses = [0] + [get_inverse(index) for index in range(1, degree + 1)]
    exponential = [1]
    base = -5 * inverses[3] % prime
    for index in range(1, degree):
        exponential.append(exponential[-1] * base * inverses[index] % prime)
    ratio = [1] + [
        (exponential[index] + exponential[index - 1]) * inverses[index + 1] % prime
        for index in range(1, degree)
    ]
    product = [1]
    for index in range(1, degree):
        total = sum(
            (-(index - offset) - degree * offset)
            * ratio[offset] * product[index - offset]
            for offset in range(1, index + 1)
        ) + sum(
            ratio[offset] * product[index - 1 - offset]
            for offset in range(index)
        )
        product.append(total * inverses[index] % prime)
    return factorial(last) * pow(3, last, prime) * product[last] % prime


def check_examples():
    # Coefficients multiplied by n! 3^n, as in the Example field.
    logarithm = [0, 3, 6, 51, 360, 5715, 70920, 1634715, 29206440,
                 880341075, 20578357800, 765371614275, 22128348997800]
    power = [1, 8, 80, 1032, 16320, 307848, 6738624, 168294600,
             4718840256, 146939658120, 5028536908224, 187710703997832,
             7587706672658880]
    series = [Fraction(a, factorial(n)*3**n) for n, a in enumerate(OEIS)]
    reduced = ("1 1 5/6 22/27 55/72 103/135 14417/19440 283/378 "
               "115181/155520 184309/244944 94744699/125971200 "
               "2791276273/3637418400 14709891713/19046845440 "
               "1345444691309/1702311811200 127883500285/159993501696 "
               "2637791930244871/3217369323168000")
    if series[:16] != list(map(Fraction, reduced.split())):
        raise SystemExit("Reduced fractions differ.")
    y, p = [Fraction(0)], [Fraction(1)]
    for n in range(1, 13):
        # G y' = G' and p' = (8/3) y' p.
        y.append(series[n] - sum(k*y[k]*series[n-k]/n for k in range(1, n)))
        p.append(Fraction(8, 3*n)*sum(k*y[k]*p[n-k] for k in range(1, n+1)))
        scale = factorial(n)*3**n
        if y[n]*scale != logarithm[n] or p[n]*scale != power[n]:
            raise SystemExit(f"Example differs at degree {n}.")
    print("Logarithm and power match through degree 12, reduced series through 15.")


def main():
    check_examples()
    constants = polynomial_constants(719)
    if [1] + [3 * entry for entry in constants[:19]] != list(OEIS):
        raise SystemExit('The listed coefficients of A281186 do not match.')
    if min(constants[:719]) <= 0 or constants[719] >= 0:
        raise SystemExit('The coefficient signs do not match.')
    print('A281186: listed terms of degrees 0 through 19 match exactly.')
    print('Degrees 0 through 719: positive; degree 720: negative.')
    print('SHA-256 of the signed decimal integer Q_719(0):',
          hashlib.sha256(str(constants[719]).encode('ascii')).hexdigest())
    for prime in (1009, 1013, 1019):
        residue = inversion_residue(720, prime)
        if residue != constants[719] % prime:
            raise SystemExit(f'Degree-720 residues disagree modulo {prime}.')
        print(f'Degree 720: formal inversion agrees on Q_719(0) modulo {prime} ({residue}).')


if __name__ == '__main__':
    main()
