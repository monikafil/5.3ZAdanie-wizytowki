from faker import Faker
fake = Faker("pl_PL")


class BaseContact:
    def __init__(self, imie, nazwisko, email, telefon_prywatny):
        if not imie or not nazwisko:
            raise ValueError("Imię i nazwisko nie mogą być puste")

        self.imie = imie
        self.nazwisko = nazwisko
        self.email = email
        self.telefon_prywatny = telefon_prywatny

    def __str__(self):
        return f"{self.imie} {self.nazwisko} - {self.email}"

    def contact(self):
        print(f"Wybieram numer {self.telefon_prywatny} i dzwonię do {self.imie} {self.nazwisko}")

    @property
    def label_length(self):
        return len(f"{self.imie} {self.nazwisko}")


class BusinessContact(BaseContact):
    def __init__(self, imie, nazwisko, email, telefon_prywatny, stanowisko, firma, telefon_sluzbowy):
        super().__init__(imie, nazwisko, email, telefon_prywatny)
        self.stanowisko = stanowisko
        self.firma = firma
        self.telefon_sluzbowy = telefon_sluzbowy

    def contact(self):
        print(
            f"Wybieram numer {self.telefon_sluzbowy} i dzwonię do "
            f"{self.imie} {self.nazwisko} ({self.stanowisko}, {self.firma})"
        )


def create_contacts(typ, ilosc):
    if ilosc < 0:
        raise ValueError("Ilość kontaktów nie może być ujemna")

    lista = []

    for _ in range(ilosc):
        imie = fake.first_name()
        nazwisko = fake.last_name()
        email = fake.email()
        telefon_prywatny = fake.msisdn()
        telefon_sluzbowy = fake.phone_number()

        if typ == BaseContact:
            wiz = BaseContact(imie, nazwisko, email, telefon_prywatny)
        else: 
            wiz = BusinessContact(
                imie, nazwisko, email, telefon_prywatny,
                fake.job(), fake.company(), telefon_sluzbowy
            )

        lista.append(wiz)

    return lista
