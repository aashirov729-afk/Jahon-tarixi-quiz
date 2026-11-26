import tkinter as tk
import random

# =========================================================
# 7-SINF JAHON TARIXI
# YAKUNIY QUIZ TEST
# 1-QISM = 30 TA
# 2-QISM = 30 TA
# =========================================================

PART1 = [
    {
        "q": "G'arbiy Rim imperiyasi qachon qulagan?",
        "a": ["395-yilda", "410-yilda", "476-yilda", "527-yilda"],
        "c": "476-yilda"
    },
    {
        "q": "Franklar davlatining mashhur hukmdori kim?",
        "a": ["Xlodvig", "Yustinian", "Chingizxon", "Mehmed II"],
        "c": "Xlodvig"
    },
    {
        "q": "Karl Buyuk qachon imperator deb e'lon qilingan?",
        "a": ["732-yilda", "800-yilda", "843-yilda", "962-yilda"],
        "c": "800-yilda"
    },
    {
        "q": "Vizantiya imperiyasining poytaxti qaysi shahar edi?",
        "a": ["Rim", "Konstantinopol", "Afina", "Quddus"],
        "c": "Konstantinopol"
    },
    {
        "q": "Vizantiya imperiyasining mashhur hukmdori kim?",
        "a": ["Yustinian", "Xlodvig", "Karl Buyuk", "Chingizxon"],
        "c": "Yustinian"
    },
    {
        "q": "Yustinian davrida tuzilgan mashhur qonunlar to'plami nima?",
        "a": ["Yustinian kodeksi", "Magna Carta", "Salik haqiqati", "Vedalar"],
        "c": "Yustinian kodeksi"
    },
    {
        "q": "Islom dini qaysi asrda vujudga kelgan?",
        "a": ["V asrda", "VI asrda", "VII asrda", "VIII asrda"],
        "c": "VII asrda"
    },
    {
        "q": "Islom dinining muqaddas kitobi nima?",
        "a": ["Bibliya", "Qur'on", "Tavrot", "Vedalar"],
        "c": "Qur'on"
    },
    {
        "q": "Hijrat qachon sodir bo'lgan?",
        "a": ["570-yilda", "610-yilda", "622-yilda", "632-yilda"],
        "c": "622-yilda"
    },
    {
        "q": "Umaviylar davrida xalifalik poytaxti qaysi shahar edi?",
        "a": ["Damashq", "Bag'dod", "Qohira", "Makka"],
        "c": "Damashq"
    },
    {
        "q": "Abbosiylar davrida xalifalik poytaxti qaysi shahar bo'lgan?",
        "a": ["Bag'dod", "Damashq", "Qohira", "Quddus"],
        "c": "Bag'dod"
    },
    {
        "q": "Bag'doddagi mashhur ilmiy markaz nima deb atalgan?",
        "a": ["Bayt ul-hikma", "Kolizey", "Akropol", "Senat"],
        "c": "Bayt ul-hikma"
    },
    {
        "q": "Feodalning yer-mulki nima deb atalgan?",
        "a": ["Feod", "Polis", "Forum", "Gildiya"],
        "c": "Feod"
    },
    {
        "q": "Ritsarlar asosan kimlardan tashkil topgan?",
        "a": ["Harbiy feodallardan", "Savdogarlardan", "Dehqonlardan", "Rohiblardan"],
        "c": "Harbiy feodallardan"
    },
    {
        "q": "Hunarmandlarning o'rta asrlardagi birlashmasi nima?",
        "a": ["Sex", "Gildiya", "Feod", "Senat"],
        "c": "Sex"
    },
    {
        "q": "Savdogarlarning o'rta asrlardagi birlashmasi nima?",
        "a": ["Gildiya", "Sex", "Feod", "Senat"],
        "c": "Gildiya"
    },
    {
        "q": "Magna Carta qaysi davlat tarixiga tegishli?",
        "a": ["Angliya", "Fransiya", "Ispaniya", "Italiya"],
        "c": "Angliya"
    },
    {
        "q": "Magna Carta qachon qabul qilingan?",
        "a": ["1066-yilda", "1215-yilda", "1315-yilda", "1415-yilda"],
        "c": "1215-yilda"
    },
    {
        "q": "Birinchi salib yurishi qachon boshlangan?",
        "a": ["1096-yilda", "1054-yilda", "1204-yilda", "1291-yilda"],
        "c": "1096-yilda"
    },
    {
        "q": "Salib yurishlarining asosiy maqsadlaridan biri nima edi?",
        "a": ["Quddusni egallash", "Xitoyni egallash", "Yaponiyani egallash", "Afrikani egallash"],
        "c": "Quddusni egallash"
    },
    {
        "q": "1054-yilda xristian cherkovi qanday bo'lingan?",
        "a": ["Katolik va pravoslav", "Islom va xristian", "Buddaviylik va hinduizm", "Protestant va yahudiy"],
        "c": "Katolik va pravoslav"
    },
    {
        "q": "Buyuk Ipak yo'li asosan nimani bog'lagan?",
        "a": ["Sharq va G'arbni", "Afrika va Amerikani", "Avstraliya va Yevropani", "Faqat Hindistonni"],
        "c": "Sharq va G'arbni"
    },
    {
        "q": "Buyuk Ipak yo'li orqali mashhur qanday mahsulot tashilgan?",
        "a": ["Ipak", "Neft", "Ko'mir", "Kauchuk"],
        "c": "Ipak"
    },
    {
        "q": "Mo'g'ullar imperiyasining asoschisi kim?",
        "a": ["Chingizxon", "Amir Temur", "Botuxon", "Xubilayxon"],
        "c": "Chingizxon"
    },
    {
        "q": "Chingizxonning asl ismi nima edi?",
        "a": ["Temuchin", "Botuxon", "O'qtoy", "Chig'atoy"],
        "c": "Temuchin"
    },
    {
        "q": "Chingizxon qachon buyuk xon deb e'lon qilingan?",
        "a": ["1206-yilda", "1215-yilda", "1227-yilda", "1258-yilda"],
        "c": "1206-yilda"
    },
    {
        "q": "Oltin O'rda davlatiga kim asos solgan?",
        "a": ["Botuxon", "O'qtoy", "Xubilayxon", "Chig'atoy"],
        "c": "Botuxon"
    },
    {
        "q": "Yapon jangchilari qanday atalgan?",
        "a": ["Samuraylar", "Ritsarlar", "Vassallar", "Gildiyachilar"],
        "c": "Samuraylar"
    },
    {
        "q": "Al-Xorazmiy qaysi fan rivojiga katta hissa qo'shgan?",
        "a": ["Matematika", "Tarix", "Musiqa", "Harbiy ish"],
        "c": "Matematika"
    },
    {
        "q": "Ibn Sino qaysi fan bilan mashhur bo'lgan?",
        "a": ["Tibbiyot", "Harbiy ish", "Me'morchilik", "Siyosat"],
        "c": "Tibbiyot"
    }
]


PART2 = [
    {
        "q": "Beruniy qaysi fanlar bilan mashhur bo'lgan?",
        "a": ["Astronomiya va geografiya", "Faqat musiqa", "Faqat siyosat", "Faqat harbiy ish"],
        "c": "Astronomiya va geografiya"
    },
    {
        "q": "Gutenberg nimani rivojlantirgan?",
        "a": ["Kitob bosish dastgohini", "Kompasni", "Bug' mashinasini", "Telefonni"],
        "c": "Kitob bosish dastgohini"
    },
    {
        "q": "Gotika uslubi asosan qaysi sohaga tegishli?",
        "a": ["Me'morchilik", "Dehqonchilik", "Harbiy ish", "Savdo"],
        "c": "Me'morchilik"
    },
    {
        "q": "O'rta asr qal'alari asosan nima uchun qurilgan?",
        "a": ["Mudofaa uchun", "Savdo uchun", "Ta'lim uchun", "Faqat ibodat uchun"],
        "c": "Mudofaa uchun"
    },
    {
        "q": "Monastirlarda asosan kimlar yashagan?",
        "a": ["Rohiblar", "Ritsarlar", "Savdogarlar", "Dehqonlar"],
        "c": "Rohiblar"
    },
    {
        "q": "O'rta asr universitetlaridan biri qaysi shaharda tashkil topgan?",
        "a": ["Bolonya", "Moskva", "Berlin", "Madrid"],
        "c": "Bolonya"
    },
    {
        "q": "Usmonli davlatining asoschisi kim?",
        "a": ["Usmon I", "Mehmed II", "Sulaymon I", "Murad I"],
        "c": "Usmon I"
    },
    {
        "q": "Konstantinopol 1453-yilda kim tomonidan egallangan?",
        "a": ["Usmonli turklar", "Franklar", "Mo'g'ullar", "Vikinglar"],
        "c": "Usmonli turklar"
    },
    {
        "q": "Yuz yillik urush qaysi davlatlar o'rtasida bo'lgan?",
        "a": ["Angliya va Fransiya", "Fransiya va Ispaniya", "Angliya va Germaniya", "Italiya va Vizantiya"],
        "c": "Angliya va Fransiya"
    },
    {
        "q": "Janna d'Ark qaysi davlat tarixida mashhur?",
        "a": ["Fransiya", "Angliya", "Ispaniya", "Italiya"],
        "c": "Fransiya"
    },
    {
        "q": "Venetsiya o'rta asrlarda nimasi bilan mashhur bo'lgan?",
        "a": ["Dengiz savdosi", "Dehqonchilik", "Konchilik", "Chorvachilik"],
        "c": "Dengiz savdosi"
    },
    {
        "q": "O'rta asr Yevropasida cherkov rahbari kim edi?",
        "a": ["Papa", "Xalifa", "Syogun", "Qirol"],
        "c": "Papa"
    },
    {
        "q": "Feodalizmda vassal kimga xizmat qilgan?",
        "a": ["O'z feodaliga", "Savdogarga", "Hunarmandga", "Rohibga"],
        "c": "O'z feodaliga"
    },
    {
        "q": "O'rta asr shaharlarining rivojlanishiga nima katta ta'sir ko'rsatgan?",
        "a": ["Savdo va hunarmandchilik", "Faqat ovchilik", "Faqat chorvachilik", "Faqat urush"],
        "c": "Savdo va hunarmandchilik"
    },
    {
        "q": "Mayyalar qaysi hududda yashagan?",
        "a": ["Markaziy Amerikada", "Yevropada", "Afrikada", "Sharqiy Osiyoda"],
        "c": "Markaziy Amerikada"
    },
    {
        "q": "Inkalar davlati qaysi qit'ada joylashgan?",
        "a": ["Janubiy Amerikada", "Yevropada", "Afrikada", "Osiyoda"],
        "c": "Janubiy Amerikada"
    },
    {
        "q": "Azteklar davlati qayerda joylashgan edi?",
        "a": ["Meksikada", "Fransiyada", "Hindistonda", "Misrda"],
        "c": "Meksikada"
    },
    {
        "q": "Mali davlati qaysi qit'ada joylashgan?",
        "a": ["Afrikada", "Yevropada", "Osiyoda", "Amerikada"],
        "c": "Afrikada"
    },
    {
        "q": "Mali davlatining mashhur hukmdori kim?",
        "a": ["Mansa Muso", "Karl Buyuk", "Yustinian", "Xlodvig"],
        "c": "Mansa Muso"
    },
    {
        "q": "Sahroi Kabir orqali savdoda qaysi mahsulotlar muhim bo'lgan?",
        "a": ["Oltin va tuz", "Choy va ipak", "Neft va ko'mir", "Paxta va kauchuk"],
        "c": "Oltin va tuz"
    },
    {
        "q": "Yaponiyaning harbiy hukmdori qanday atalgan?",
        "a": ["Syogun", "Xalifa", "Papa", "Sulton"],
        "c": "Syogun"
    },
    {
        "q": "Buddaviylik Yaponiyaga asosan qayerdan kirib kelgan?",
        "a": ["Koreya va Xitoydan", "Arabistondan", "Afrikadan", "Ispaniyadan"],
        "c": "Koreya va Xitoydan"
    },
    {
        "q": "Xitoyning mashhur o'rta asr sulolalaridan biri qaysi?",
        "a": ["Tan", "Franklar", "Merovinglar", "Tudorlar"],
        "c": "Tan"
    },
    {
        "q": "Koreya qayerda joylashgan?",
        "a": ["Koreya yarimorolida", "Arabiston yarimorolida", "Bolqon yarimorolida", "Skandinaviya yarimorolida"],
        "c": "Koreya yarimorolida"
    },
    {
        "q": "Hindistonda qaysi dinlar keng tarqalgan?",
        "a": ["Hinduizm va buddaviylik", "Faqat xristianlik", "Faqat yahudiylik", "Faqat sintoizm"],
        "c": "Hinduizm va buddaviylik"
    },
    {
        "q": "Tarixiy manbalar nima uchun kerak?",
        "a": ["O'tmishni o'rganish uchun", "Ob-havoni boshqarish uchun", "Vaqtni to'xtatish uchun", "Kelajakni aniq bilish uchun"],
        "c": "O'tmishni o'rganish uchun"
    },
    {
        "q": "Xronologiya nimani bildiradi?",
        "a": ["Voqealarning vaqt bo'yicha ketma-ketligini", "Faqat xaritalarni", "Faqat shaxslar ro'yxatini", "Faqat iqtisodiy ma'lumotlarni"],
        "c": "Voqealarning vaqt bo'yicha ketma-ketligini"
    },
    {
        "q": "O'rta asrlarda ritsarlar asosan qanday vazifani bajargan?",
        "a": ["Harbiy xizmat", "Savdo", "Dehqonchilik", "Kitob chop etish"],
        "c": "Harbiy xizmat"
    },
    {
        "q": "O'rta asr shaharlarida bozorlar nima uchun muhim bo'lgan?",
        "a": ["Savdo uchun", "Ibodat uchun", "Harbiy mashg'ulot uchun", "Faqat sud uchun"],
        "c": "Savdo uchun"
    },
    {
        "q": "O'rta asr universitetlarida qaysi fanlar o'qitilgan?",
        "a": ["Huquq, tibbiyot, falsafa va ilohiyot", "Faqat harbiy fan", "Faqat dehqonchilik", "Faqat savdo"],
        "c": "Huquq, tibbiyot, falsafa va ilohiyot"
    }
]


# =========================================================
# SAVOLLAR SONINI TEKSHIRISH
# =========================================================

assert len(PART1) == 30, "1-QISM 30 TA EMAS!"
assert len(PART2) == 30, "2-QISM 30 TA EMAS!"


# =========================================================
# OYNA
# =========================================================

root = tk.Tk()
root.title("7-SINF JAHON TARIXI - YAKUNIY QUIZ")
root.geometry("950x720")
root.resizable(False, False)
root.configure(bg="#101936")

questions = []
current_question = 0
score = 0
current_part = 1
answered = False


# =========================================================
# OYNANI TOZALASH
# =========================================================

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


# =========================================================
# BOSH MENYU
# =========================================================

def main_menu():
    clear_window()

    tk.Label(
        root,
        text="🌍 7-SINF JAHON TARIXI",
        font=("Arial", 30, "bold"),
        fg="white",
        bg="#101936"
    ).pack(pady=(35, 5))

    tk.Label(
        root,
        text="YAKUNIY QUIZ TEST",
        font=("Arial", 24, "bold"),
        fg="#FFD700",
        bg="#101936"
    ).pack()

    tk.Label(
        root,
        text="📚 2022-YILGI NASHR ASOSIDA",
        font=("Arial", 15, "bold"),
        fg="#66CCFF",
        bg="#101936"
    ).pack(pady=12)

    tk.Button(
        root,
        text="📘 1-QISM — 30 TA TEST",
        font=("Arial", 18, "bold"),
        width=30,
        height=2,
        bg="#2874A6",
        fg="white",
        command=lambda: start_quiz(1)
    ).pack(pady=10)

    tk.Button(
        root,
        text="🏆 2-QISM — 30 TA TEST",
        font=("Arial", 18, "bold"),
        width=30,
        height=2,
        bg="#8E44AD",
        fg="white",
        command=lambda: start_quiz(2)
    ).pack(pady=10)

    tk.Label(
        root,
        text="⭐ JAMI: 60 TA SAVOL ⭐",
        font=("Arial", 17, "bold"),
        fg="#00FF88",
        bg="#101936"
    ).pack(pady=15)

    tk.Label(
        root,
        text="✨ YARATUVCHI: ASHIROV ALIBEK ✨",
        font=("Arial", 21, "bold"),
        fg="#FFD700",
        bg="#101936"
    ).pack(side="bottom", pady=25)


# =========================================================
# TESTNI BOSHLASH
# =========================================================

def start_quiz(part):
    global questions
    global current_question
    global score
    global current_part

    current_part = part
    current_question = 0
    score = 0

    if part == 1:
        questions = PART1.copy()
    else:
        questions = PART2.copy()

    random.shuffle(questions)
    show_question()


# =========================================================
# SAVOLNI KO'RSATISH
# =========================================================

def show_question():
    global answered

    answered = False
    clear_window()

    if current_question >= 30:
        show_result()
        return

    item = questions[current_question]

    tk.Button(
        root,
        text="🏠 MENYUGA QAYTISH",
        font=("Arial", 12, "bold"),
        bg="#C0392B",
        fg="white",
        command=main_menu
    ).pack(anchor="ne", padx=20, pady=10)

    tk.Label(
        root,
        text=f"📚 {current_part}-QISM",
        font=("Arial", 18, "bold"),
        fg="#FFD700",
        bg="#101936"
    ).pack()

    tk.Label(
        root,
        text=f"SAVOL {current_question + 1} / 30",
        font=("Arial", 16, "bold"),
        fg="#66CCFF",
        bg="#101936"
    ).pack(pady=5)

    tk.Label(
        root,
        text=item["q"],
        font=("Arial", 19, "bold"),
        fg="white",
        bg="#101936",
        wraplength=850,
        justify="center"
    ).pack(pady=20)

    buttons = []

    answers = item["a"].copy()
    random.shuffle(answers)

    for answer in answers:
        button = tk.Button(
            root,
            text=answer,
            font=("Arial", 14, "bold"),
            width=55,
            height=2,
            bg="#2874A6",
            fg="white"
        )

        button.config(
            command=lambda b=button, a=answer:
            check_answer(b, a, item["c"], buttons)
        )

        button.pack(pady=4)
        buttons.append(button)

    tk.Label(
        root,
        text=f"⭐ To'g'ri javoblar: {score}",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#101936"
    ).pack(pady=8)


# =========================================================
# JAVOBNI TEKSHIRISH
# =========================================================

def check_answer(clicked_button, selected, correct, buttons):
    global score
    global answered

    if answered:
        return

    answered = True

    for button in buttons:
        button.config(state="disabled")

    if selected == correct:
        score += 1

        clicked_button.config(
            bg="#27AE60",
            fg="white"
        )

        tk.Label(
            root,
            text="🎉 TO'G'RI JAVOB! 🎉",
            font=("Arial", 20, "bold"),
            fg="#00FF88",
            bg="#101936"
        ).pack(pady=8)

        show_stars()

    else:
        clicked_button.config(
            bg="#E74C3C",
            fg="white"
        )

        for button in buttons:
            if button.cget("text") == correct:
                button.config(
                    bg="#27AE60",
                    fg="white"
                )

        tk.Label(
            root,
            text="🔴 SIZNING JAVOBINGIZ XATO!",
            font=("Arial", 17, "bold"),
            fg="#FF3333",
            bg="#101936"
        ).pack(pady=5)

        tk.Label(
            root,
            text=f"🟢 TO'G'RI JAVOB: {correct}",
            font=("Arial", 17, "bold"),
            fg="#00FF88",
            bg="#101936"
        ).pack(pady=5)

        tk.Label(
            root,
            text="😔 Xafa bo'lmang! BU SAFAR YUTASIZ! 💪",
            font=("Arial", 18, "bold"),
            fg="#FFD700",
            bg="#101936"
        ).pack(pady=8)

    root.after(1800, next_question)


# =========================================================
# YULDUZLAR
# =========================================================

def show_stars():
    stars = []

    for i in range(25):
        star = tk.Label(
            root,
            text=random.choice(["⭐", "🌟", "✨"]),
            font=("Arial", random.randint(18, 30)),
            bg="#101936"
        )

        star.place(
            x=random.randint(20, 880),
            y=random.randint(100, 500)
        )

        stars.append(star)

    root.after(1000, lambda: remove_stars(stars))


def remove_stars(stars):
    for star in stars:
        star.destroy()


# =========================================================
# KEYINGI SAVOL
# =========================================================

def next_question():
    global current_question

    current_question += 1
    show_question()


# =========================================================
# NATIJA
# =========================================================

def show_result():
    clear_window()

    wrong = 30 - score
    percent = score * 100 // 30

    tk.Label(
        root,
        text="🏆 TEST YAKUNLANDI! 🏆",
        font=("Arial", 30, "bold"),
        fg="#FFD700",
        bg="#101936"
    ).pack(pady=35)

    tk.Label(
        root,
        text=f"TO'G'RI JAVOBLAR: {score} / 30",
        font=("Arial", 22, "bold"),
        fg="#00FF88",
        bg="#101936"
    ).pack(pady=10)

    tk.Label(
        root,
        text=f"XATO JAVOBLAR: {wrong}",
        font=("Arial", 19, "bold"),
        fg="white",
        bg="#101936"
    ).pack(pady=8)

    tk.Label(
        root,
        text=f"NATIJA: {percent}%",
        font=("Arial", 21, "bold"),
        fg="#66CCFF",
        bg="#101936"
    ).pack(pady=8)

    if score >= 27:
        tk.Label(
            root,
            text="🌟🌟🌟 AJOYIB NATIJA! 🌟🌟🌟",
            font=("Arial", 20, "bold"),
            fg="#FFD700",
            bg="#101936"
        ).pack(pady=12)

    elif score >= 21:
        tk.Label(
            root,
            text="👏 JUDA YAXSHI NATIJA!",
            font=("Arial", 20, "bold"),
            fg="#00FF88",
            bg="#101936"
        ).pack(pady=12)

    else:
        tk.Label(
            root,
            text="💪 Xafa bo'lmang! Yana urinib ko'ring!",
            font=("Arial", 18, "bold"),
            fg="#FFD700",
            bg="#101936"
        ).pack(pady=12)

    tk.Button(
        root,
        text="🔄 QAYTADAN ISHLASH",
        font=("Arial", 16, "bold"),
        width=25,
        height=2,
        bg="#8E44AD",
        fg="white",
        command=lambda: start_quiz(current_part)
    ).pack(pady=8)

    tk.Button(
        root,
        text="🏠 BOSH MENYU",
        font=("Arial", 16, "bold"),
        width=25,
        height=2,
        bg="#2874A6",
        fg="white",
        command=main_menu
    ).pack(pady=8)

    tk.Label(
        root,
        text="✨ YARATUVCHI: ASHIROV ALIBEK ✨",
        font=("Arial", 20, "bold"),
        fg="#FFD700",
        bg="#101936"
    ).pack(side="bottom", pady=20)


# =========================================================
# BOSHLASH
# =========================================================

main_menu()
root.mainloop()
