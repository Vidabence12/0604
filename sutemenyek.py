class Sutemeny:
    def __init__(self, nev: str, tipus: str, ar: int):
        self.nev, self.tipus, self.ar = nev, tipus, ar


def beolvasas(fajlnev: str):
    with open(fajlnev, encoding="utf-8") as f:
        return [Sutemeny(n, t, int(a))
                for line in f
                if (parts := line.strip().split(";")) and len(parts) == 3 and parts[2].isdigit()
                for n, t, a in [parts]]


def akcios_tortak_fajlba(sutemenyek, fajlnev: str):
    with open(fajlnev, "w", encoding="utf-8") as f:
        for s in sutemenyek:
            if s.tipus == "torta" and s.ar < 10000:
                f.write(f"{s.nev};{s.tipus};{round(s.ar * 0.9)}\n")


if __name__ == "__main__":
    sutemenyek = beolvasas("cuki.txt")
    print("d) feladat:")
    print(f"A cuki.txt-ben osszesen {len(sutemenyek)} sutemeny talalhato.")
    print()
    print("e) feladat:")
    print(f"A vegyes sutemenyek ara osszesen {sum(s.ar for s in sutemenyek if s.tipus == 'vegyes')} Ft.")
    print()
    print("f) feladat:")
    print("Az akciosTortak.txt fajl elkeszult.")
    akcios_tortak_fajlba(sutemenyek, "akciosTortak.txt")
