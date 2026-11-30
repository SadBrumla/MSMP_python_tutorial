class Komponenta:
    def __init__(self, nazev: str, vykon_bonus: int, prilnavost_bonus: int):
        self.nazev = nazev
        self.vykon_bonus = vykon_bonus
        self.prilnavost_bonus = prilnavost_bonus

    def __str__(self):
        return f"{self.nazev} (Výkon +{self.vykon_bonus}, Přilnavost +{self.prilnavost_bonus})"


class Motor(Komponenta):
    # Motor přidává hlavně výkon
    def __init__(self, nazev: str, vykon_bonus: int):
        super().__init__(nazev, vykon_bonus=vykon_bonus, prilnavost_bonus=0)


class Pneumatiky(Komponenta):
    # Pneumatiky přidávají hlavně přilnavost
    def __init__(self, nazev: str, prilnavost_bonus: int, do_deste: bool = False):
        super().__init__(nazev, vykon_bonus=0, prilnavost_bonus=prilnavost_bonus)
        self.do_deste = do_deste


class Trat:
    def __init__(self, nazev: str, typ: str, prsi: bool):
        self.nazev = nazev
        self.typ = typ      # např. "rovinky" nebo "zatacky"
        self.prsi = prsi    # True = mokro, False = sucho

    def __str__(self):
        pocasi = "Déšť (mokro)" if self.prsi else "Slunečno (sucho)"
        return f"{self.nazev} | Typ: {self.typ} | Počasí: {pocasi}"


class Auto:
    def __init__(self, nazev: str, zakladni_vykon: int, zakladni_prilnavost: int):
        self.nazev = nazev
        self.zakladni_vykon = zakladni_vykon
        self.zakladni_prilnavost = zakladni_prilnavost
        self.motor = None
        self.pneumatiky = None

    def namontuj_motor(self, motor: Motor):
        self.motor = motor
        print(f"[{self.nazev}] Namontován motor: {motor.nazev}")

    def namontuj_pneumatiky(self, pneu: Pneumatiky):
        self.pneumatiky = pneu
        print(f"[{self.nazev}] Obuty pneumatiky: {pneu.nazev}")

    def vypocitej_skore_zavodu(self, trat: Trat) -> int:
        vykon = self.zakladni_vykon + (self.motor.vykon_bonus if self.motor else 0)
        prilnavost = self.zakladni_prilnavost + (self.pneumatiky.prilnavost_bonus if self.pneumatiky else 0)

        # Vliv trati (rovinky zvýhodňují výkon, zatáčky přilnavost)
        if trat.typ == "rovinky":
            body = vykon * 2 + prilnavost
        else:
            body = vykon + prilnavost * 2

        # Vliv počasí (špatné pneumatiky na vodě výrazně zpomalí)
        if trat.prsi:
            if self.pneumatiky and self.pneumatiky.do_deste:
                body += 15  # Bonus za správnou volbu
            else:
                body -= 20  # Penalizace za smyk na suchých pneu

        return max(1, body)

class Hrac(Auto):
    def __init__(self, nazev: str):
        super().__init__(nazev, zakladni_vykon=10, zakladni_prilnavost=10)
        self.garaz_motory = []
        self.garaz_pneu = []

    def ziskej_dil(self, dil: Komponenta):
        if isinstance(dil, Motor):
            self.garaz_motory.append(dil)
        elif isinstance(dil, Pneumatiky):
            self.garaz_pneu.append(dil)
        print(f"Nový díl v garáži: {dil}")


class Souper(Auto):
    def __init__(self, nazev: str, vykon: int, prilnavost: int, odmena: Komponenta = None):
        super().__init__(nazev, zakladni_vykon=vykon, zakladni_prilnavost=prilnavost)
        self.odmena = odmena


def vyber_z_garaze(seznam_dilu: list, typ_dilu: str):
    print(f"\nVyber {typ_dilu}:")
    for i, dil in enumerate(seznam_dilu):
        print(f"  [{i + 1}] {dil}")
    
    while True:
        volba = input("Zadej číslo dílu: ").strip()
        if volba.isdigit() and 1 <= int(volba) <= len(seznam_dilu):
            return seznam_dilu[int(volba) - 1]
        print("Neplatná volba, zkus to znovu.")


def zavod(hrac: Hrac, souper: Souper, trat: Trat):
    print("\n" + "=" * 45)
    print(f"DALŠÍ ZÁVOD: {trat}")
    print(f"SOUPEŘ: {souper.nazev}")
    print("=" * 45)

    # 1. Příprava auta v garáži podle trati a počasí
    vybrany_motor = vyber_z_garaze(hrac.garaz_motory, "motor")
    hrac.namontuj_motor(vybrany_motor)

    vybrane_pneu = vyber_z_garaze(hrac.garaz_pneu, "pneumatiky")
    hrac.namontuj_pneumatiky(vybrane_pneu)

    # 2. Vyhodnocení závodu
    skore_hrac = hrac.vypocitej_skore_zavodu(trat)
    skore_souper = souper.vypocitej_skore_zavodu(trat)

    print(f"\nVýsledek na trati {trat.nazev}:")
    print(f" -> {hrac.nazev}: {skore_hrac} bodů")
    print(f" -> {souper.nazev}: {skore_souper} bodů")

    if skore_hrac >= skore_souper:
        print(f"VÍTĚZSTVÍ! Porazil jsi soupeře {souper.nazev}!")
        if souper.odmena:
            hrac.ziskej_dil(souper.odmena)
        return True
    else:
        print(f"PROHRA! {souper.nazev} byl tentokrát rychlejší.")
        return False


### 


if __name__ == "__main__":
    # 1. Základní díly do začátku
    seriovy_motor = Motor("Sériový 1.4 MPI", vykon_bonus=5)
    sportovni_motor = Motor("Přeplňovaný 2.0 Turbo", vykon_bonus=15)
    zavodni_v8 = Motor("Závodní V8", vykon_bonus=28)

    letni_pneu = Pneumatiky("Běžné letní pneu", prilnavost_bonus=5, do_deste=False)
    mokre_pneu = Pneumatiky("Mokré pneu do deště", prilnavost_bonus=10, do_deste=True)
    slicky = Pneumatiky("Závodní slicky", prilnavost_bonus=22, do_deste=False)

    # 2. Vytvoření hráče a naplnění garáže
    moje_auto = Hrac("Škoda Speciál")
    moje_auto.ziskej_dil(seriovy_motor)
    moje_auto.ziskej_dil(letni_pneu)
    moje_auto.ziskej_dil(mokre_pneu)

    # 3. Definice tratí a soupeřů (každý soupeř drží odměnu pro další kolo)
    sezona = [
        (Trat("Letiště Líně", typ="rovinky", prsi=False),
         Souper("Pepa v Tuningu", vykon=16, prilnavost=12, odmena=sportovni_motor)),

        (Trat("Horské serpentiny", typ="zatacky", prsi=True),
         Souper("Král Okresky", vykon=22, prilnavost=25, odmena=slicky)),

        (Trat("Autodrom Most", typ="rovinky", prsi=False),
         Souper("Šampion Okruhu", vykon=42, prilnavost=35, odmena=zavodni_v8)),
    ]

    # 4. Hlavní smyčka sezóny
    for trat, souper in sezona:
        vyhral = zavod(moje_auto, souper, trat)
        if not vyhral:
            print("\nKonec sezóny – zkus příště lépe zvolit komponenty!")
            break
    else:
        print("\nGRATULACE! Vyhrál jsi celý šampionát!")