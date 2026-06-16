print("1")
import sympy as sp
cena_1_za_gram = sp.Rational(150, 650)
cena_2_za_gram = sp.Rational(120, 500)
if cena_1_za_gram < cena_2_za_gram:
    cena_levnejsi = cena_1_za_gram
    cena_drazsi = cena_2_za_gram
else:
    cena_levnejsi = cena_2_za_gram
    cena_drazsi = cena_1_za_gram
utrata = 600
hmotnost_boruvek = utrata / cena_levnejsi
cena_u_drazsiho = hmotnost_boruvek * cena_drazsi
print(f"Hmotnost koupených borůvek: {hmotnost_boruvek} g")
print(f"Cena u dražšího prodejce: {cena_u_drazsiho} Kč")

print("4")
a = sp.Symbol('a', real=True)
citatel = (1 - 2*a)**2
jmenovatel = ((1 + 4*a**2) / (1 + 2*a)) - 2*a
vyraz = citatel / jmenovatel
zjednoduseny_vyraz = sp.simplify(vyraz)
print("Původní výraz:")
sp.pprint(vyraz)
print("\nZjednodušený výraz:")
sp.pprint(zjednoduseny_vyraz)

print("7")
import sympy as sp
x, y, z = sp.symbols('x y z', real=True)
rovnice1 = sp.Eq(x + 2*y + z, 15)
rovnice2 = sp.Eq(x - 2*y + z, 3)
rovnice3 = sp.Eq(2*x + 3*z, 9)
reseni = sp.solve([rovnice1, rovnice2, rovnice3], (x, y, z))
print("Řešení soustavy rovnic:")
print(reseni)

print("10")
import sympy as sp
x = sp.Symbol('x', real=True)
rovnice = sp.Eq(sp.log(x, 4), 5)
reseni_x = sp.solve(rovnice, x)[0]
print(f"Vypočtená hodnota x: {reseni_x} (neboli 4^5 = {int(reseni_x)})")
print("-" * 40)
vyraz1 = sp.log(reseni_x, 4)**3
vyraz2 = sp.log(reseni_x**3, 4)
print(f"Výsledek (log4x)^3 = {sp.simplify(vyraz1)}")
print(f"Výsledek log4x^3   = {sp.simplify(vyraz2)}")

#print("12")
# s tím si nevím rady

print("16")
# s tím si taky nevím rady

print("22")
import sympy as sp
n = sp.Symbol('n', integer=True, positive=True)
a1 = 240
d = 4
an = 2000
rovnice = sp.Eq(an, a1 + (n - 1) * d)
pocet_vlaken = sp.solve(rovnice, n)[0]
print(f"Počet vláken v pavučině: {pocet_vlaken}")
