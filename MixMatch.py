VALID_WORDS = [
    "aku", "kamu", "dia", "kami", "kita", "mereka", "anak", "orang",
    "guru", "murid", "ibu", "ayah", "makan", "minum", "tidur", "belajar",
    "bermain", "bekerja", "membaca", "menulis", "sekolah", "rumah", "kantor",
    "pasar", "taman", "bola", "buku", "meja", "kursi", "mobil", "motor",
    "pagi", "siang", "sore", "malam", "pergi", "datang", "pulang"
]

kata_terurut = sorted(VALID_WORDS, key=len, reverse=True)

print(kata_terurut)