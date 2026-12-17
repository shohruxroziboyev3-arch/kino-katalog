katalog = {
    "Inception": {
        "janr": "Fantastika",
        "yil": 2010,
        "baholar": [5, 4.5, 5],
    },
    "Breaking Bad": {
        "janr": "Drama",
        "yil": 2008,
        "baholar": [5, 5, 4.8],
    },
}


def ortacha_reyting_hisobla(baholar):
    if len(baholar) == 0:
        return 0.0
    return sum(baholar) / len(baholar)


def film_qoshish(katalog):
    nomi = input("Film yoki serial nomini kiriting: ").strip()
    if nomi == "":
        print("Nom bo'sh bo'lmasligi kerak!")
        return
    if nomi in katalog:
        print("Bu nom katalogda allaqachon mavjud!")
        return

    janr = input("Janrini kiriting: ").strip()
    yil = int(input("Chiqarilgan yilini kiriting: "))

    katalog[nomi] = {
        "janr": janr,
        "yil": yil,
        "baholar": [],
    }
    print(f"'{nomi}' katalogga qo'shildi.")


def baho_berish(katalog):
    nomi = input("Qaysi film yoki serialga baho bermoqchisiz? ").strip()
    if nomi not in katalog:
        print("Bunday nom katalogda topilmadi.")
        return

    baho = float(input("Baho kiriting (masalan, 1 dan 5 gacha): "))
    if baho < 1 or baho > 5:
        print("Baho 1 va 5 oralig'ida bo'lishi kerak!")
        return

    katalog[nomi]["baholar"].append(baho)
    print(f"'{nomi}' uchun {baho} baho qo'shildi.")


def katalog_korsatish(katalog):
    if not katalog:
        print("Katalog hozircha bo'sh.")
        return

    print("\n--- KINO / SERIAL KATALOGI ---")
    for nomi, malumot in katalog.items():
        urtacha = ortacha_reyting_hisobla(malumot["baholar"])
        baholar_soni = len(malumot["baholar"])
        print(
            f"Nomi: {nomi} | Janr: {malumot['janr']} | Yil: {malumot['yil']} | "
            f"Reyting: {urtacha:.2f} ({baholar_soni} ta baho)"
        )


def menyu():
    while True:
        print("\n1. Katalogdagi filmlarni ko'rish")
        print("2. Yangi film/serial qo'shish")
        print("3. Film/serialga baho berish")
        print("0. Chiqish")

        tanlov = input("Tanlovingizni kiriting: ").strip()

        if tanlov == "1":
            katalog_korsatish(katalog)
        elif tanlov == "2":
            film_qoshish(katalog)
        elif tanlov == "3":
            baho_berish(katalog)
        elif tanlov == "0":
            print("Dastur yakunlandi. Xayr!")
            break
        else:
            print("Noto'g'ri tanlov, qaytadan urinib ko'ring.")


menyu()