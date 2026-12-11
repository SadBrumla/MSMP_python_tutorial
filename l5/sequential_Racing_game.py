# --- 1. DATA MÍSTO TŘÍD (Slovníky a seznamy) ---

# Každý díl je jen obyčejný slovník
seriovy_motor = {"typ": "motor", "nazev": "Sériový 1.4 MPI", "vykon": 5, "prilnavost": 0}
sportovni_motor = {"typ": "motor", "nazev": "Přeplňovaný 2.0 Turbo", "vykon": 15, "prilnavost": 0}
zavodni_v8 = {"typ": "motor", "nazev": "Závodní V8", "vykon": 28, "prilnavost": 0}

letni_pneu = {"typ": "pneu", "nazev": "Běžné letní pneu", "vykon": 0, "prilnavost": 5, "do_deste": False}
mokre_pneu = {"typ": "pneu", "nazev": "Mokré pneu do deště", "vykon": 0, "prilnavost": 10, "do_deste": True}
slicky = {"typ": "pneu", "nazev": "Závodní slicky", "vykon": 0, "prilnavost": 22, "do_deste": False}

# Stav hráče držíme v jednom velkém slovníku
hrac = {
    "nazev": "Škoda Speciál",
    "zakladni_vykon": 10,
    "zakladni_prilnavost": 10,
    "motor": None,
    "pneumatiky": None,
    "garaz_motory": [seriovy_motor],
    "garaz_pneu": [letni_pneu, mokre_pneu],
}

# Sezóna jako seznam slovníků (trať + soupeř dohromady)
sezona = [
    {
        "trat_nazev": "Letiště Líně",
        "trat_typ": "rovinky",
        "prsi": False,
        "souper_nazev": "Pepa v Tuningu",
        "souper_vykon": 16,
        "souper_prilnavost": 12,
        "odmena": sportovni_motor,
    },
    {
        "trat_nazev": "Horské serpentiny",
        "trat_typ": "zatacky",
        "prsi": True,
        "souper_nazev": "Král Okresky",
        "souper_vykon": 22,
        "souper_prilnavost": 25,
        "odmena": slicky,
    },
    {
        "trat_nazev": "Autodrom Most",
        "trat_typ": "rovinky",
        "prsi": False,
        "souper_nazev": "Šampion Okruhu",
        "souper_vykon": 42,
        "souper_prilnavost": 35,
        "odmena": zavodni_v8,
    },
]


# --- 2. FUNKCE MÍSTO METOD ---

def vyber_z_garaze(seznam_dilu: list, nazev_kategorie: str) -> dict:
    print(f"\nVyber {nazev_kategorie}:")
    for i, dil in enumerate(seznam_dilu):
        print(f"  [{i + 1}] {dil['nazev']} (Výkon +{dil['vykon']}, Přilnavost +{dil['prilnavost']})")

    while True:
        volba = input("Zadej číslo dílu: ").strip()
        if volba.isdigit() and 1 <= int(volba) <= len(seznam_dilu):
            return seznam_dilu[int(volba) - 1]
        print("Neplatná volba, zkus to znovu.")


def vypocitej_skore(vykon: int, prilnavost: int, pneu: dict, trat_typ: str, prsi: bool) -> int:
    # Vliv trati
    if trat_typ == "rovinky":
        body = vykon * 2 + prilnavost
    else:
        body = vykon + prilnavost * 2

    # Vliv počasí
    if prsi:
        if pneu is not None and pneu["do_deste"]:
            body += 15
        else:
            body -= 20

    return max(1, body)


# --- 3. HLAVNÍ SEKVENCE PROGRAMU ---

for kolo in sezona:
    pocasi_text = "Déšť (mokro)" if kolo["prsi"] else "Slunečno (sucho)"
    print("\n" + "=" * 45)
    print(f"DALŠÍ ZÁVOD: {kolo['trat_nazev']} | Typ: {kolo['trat_typ']} | Počasí: {pocasi_text}")
    print(f"SOUPEŘ: {kolo['souper_nazev']}")
    print("=" * 45)

    # 1. Výběr a montáž dílů (přímý zápis do slovníku hrac)
    hrac["motor"] = vyber_z_garaze(hrac["garaz_motory"], "motor")
    print(f"[{hrac['nazev']}] Namontován motor: {hrac['motor']['nazev']}")

    hrac["pneumatiky"] = vyber_z_garaze(hrac["garaz_pneu"], "pneumatiky")
    print(f"[{hrac['nazev']}] Obuty pneumatiky: {hrac['pneumatiky']['nazev']}")

    # 2. Výpočet celkových statistik hráče
    celkovy_vykon_hrace = hrac["zakladni_vykon"] + hrac["motor"]["vykon"]
    celkova_prilnavost_hrace = hrac["zakladni_prilnavost"] + hrac["pneumatiky"]["prilnavost"]

    skore_hrac = vypocitej_skore(
        celkovy_vykon_hrace,
        celkova_prilnavost_hrace,
        hrac["pneumatiky"],
        kolo["trat_typ"],
        kolo["prsi"],
    )

    # Soupeř nemá díly, takže mu jako pneu posíláme None
    skore_souper = vypocitej_skore(
        kolo["souper_vykon"],
        kolo["souper_prilnavost"],
        None,
        kolo["trat_typ"],
        kolo["prsi"],
    )

    # 3. Vyhodnocení
    print(f"\nVýsledek na trati {kolo['trat_nazev']}:")
    print(f" -> {hrac['nazev']}: {skore_hrac} bodů")
    print(f" -> {kolo['souper_nazev']}: {skore_souper} bodů")

    if skore_hrac >= skore_souper:
        print(f"VÍTĚZSTVÍ! Porazil jsi soupeře {kolo['souper_nazev']}!")
        odmena = kolo["odmena"]
        if odmena is not None:
            if odmena["typ"] == "motor":
                hrac["garaz_motory"].append(odmena)
            elif odmena["typ"] == "pneu":
                hrac["garaz_pneu"].append(odmena)
            print(f"Nový díl v garáži: {odmena['nazev']}")
    else:
        print(f"PROHRA! {kolo['souper_nazev']} byl tentokrát rychlejší.")
        print("\nKonec sezóny – zkus příště lépe zvolit komponenty!")
        break
else:
    print("\nGRATULACE! Vyhrál jsi celý šampionát!")