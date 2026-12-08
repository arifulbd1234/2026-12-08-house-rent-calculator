# Day 63 - 2026-12-08 - House Rent Calculator
# Dhaka te basha vara + service charge + utility vag kore
# proti joner vag koto pore, seta ber kore. Roommate der sathe
# vara vag kora, notun basha neyar age mot khoroch jana - duitar
# jonnoi kaje lagbe.
# NOTE: vara/charge gulo user er deya amount theke hisab hoy;
# kono fixed rate dhora hoy nai, tai ashol vara bosalei sothik fol pabe.

import sys


def monthly_total(rent, service_charge=0, gas=0, water=0, electricity=0,
                  internet=0, other=0):
    """Bashar ek masher mot khoroch ber kore.

    rent: basha vara (tk)
    service_charge: service charge (tk, na thakle 0)
    gas, water, electricity, internet, other: utility ar onno khoroch (tk)
    """
    amounts = [rent, service_charge, gas, water, electricity, internet, other]
    if any(a < 0 for a in amounts):
        raise ValueError("Khoroch 0 ba tar beshi hote hobe.")
    if rent <= 0:
        raise ValueError("Basha vara 0 er beshi hote hobe.")
    return {
        "rent": rent,
        "service_charge": service_charge,
        "gas": gas,
        "water": water,
        "electricity": electricity,
        "internet": internet,
        "other": other,
        "total": sum(amounts),
        "utilities": gas + water + electricity + internet,
    }


def split_among_people(total, people, shares=None):
    """Mot khoroch manuser moddhe vag kore.

    total: masher mot khoroch (tk)
    people: koyjon vag korbe
    shares: na dile soman vag; dile proti joner vag-er onupat
        (jemon [2, 1, 1] mane prothom jon digun debe)
    """
    if people <= 0:
        raise ValueError("Manush er sonkha 0 er beshi hote hobe.")
    if total < 0:
        raise ValueError("Mot khoroch 0 ba tar beshi hote hobe.")
    if shares is None:
        shares = [1] * people
    if len(shares) != people:
        raise ValueError("Shares er sonkha manush er sonkhar soman hote hobe.")
    if any(s <= 0 for s in shares):
        raise ValueError("Proti share 0 er beshi hote hobe.")
    total_share = sum(shares)
    return [round(total * s / total_share, 2) for s in shares]


def rent_summary(rent, people, service_charge=0, gas=0, water=0,
                 electricity=0, internet=0, other=0, shares=None):
    """Vara + utility + vag - sob ek sathe ber kore dey."""
    bill = monthly_total(rent, service_charge, gas, water, electricity,
                         internet, other)
    per_person = split_among_people(bill["total"], people, shares)
    bill["people"] = people
    bill["per_person"] = per_person
    bill["per_person_equal"] = round(bill["total"] / people, 2)
    return bill


def show(summary):
    print(f"Basha vara: {summary['rent']} tk")
    print(f"Service charge: {summary['service_charge']} tk")
    print(f"Utility (gas+pani+bidyut+internet): {summary['utilities']} tk")
    if summary["other"]:
        print(f"Onno khoroch: {summary['other']} tk")
    print(f"Mot masik khoroch: {summary['total']} tk")
    print(f"{summary['people']} jon soman vag korle proti jon: "
          f"{summary['per_person_equal']} tk")
    if len(set(summary["per_person"])) > 1:
        print("Onupat onujayi vag:", ", ".join(
            f"{i + 1} no. jon {v} tk"
            for i, v in enumerate(summary["per_person"])))


def run_tests():
    checks = [
        ("Sudu vara 15000", monthly_total(15000)["total"], 15000),
        ("Vara+service+utility",
         monthly_total(15000, 2000, 1080, 500, 1200, 800)["total"], 20580),
        ("3 jon soman vag 21000", split_among_people(21000, 3), [7000.0, 7000.0, 7000.0]),
        ("Onupat 2:1:1 e 20000 vag",
         split_among_people(20000, 3, [2, 1, 1]), [10000.0, 5000.0, 5000.0]),
        ("2 jon, vara 12000 + utility 3000",
         rent_summary(12000, 2, 0, 1000, 500, 1000, 500)["per_person_equal"], 7500.0),
        ("Utility jogfol",
         monthly_total(10000, 0, 1080, 500, 1200, 800)["utilities"], 3580),
        ("1 jon eka thakle", split_among_people(18000, 1), [18000.0]),
    ]
    for name, got, want in checks:
        status = "OK" if got == want else "BHUL"
        print(f"[{status}] {name}: pelam {got}, chai {want}")
        assert got == want, f"{name} fail: {got} != {want}"
    print("✅ Sob test pass: 7 ta hisab milche.")


def main():
    args = sys.argv[1:]
    if "--test" in args:
        run_tests()
        return

    print("House Rent Calculator")
    rent = float(input("Basha vara (tk): "))
    service = float(input("Service charge (tk, na thakle 0): ") or "0")
    gas = float(input("Gas bill (tk, na thakle 0): ") or "0")
    water = float(input("Pani bill (tk, na thakle 0): ") or "0")
    electricity = float(input("Bidyut bill (tk, na thakle 0): ") or "0")
    internet = float(input("Internet bill (tk, na thakle 0): ") or "0")
    people = int(input("Koyjon vag korbe? [1]: ") or "1")
    print()
    show(rent_summary(rent, people, service, gas, water,
                      electricity, internet))


if __name__ == "__main__":
    main()
