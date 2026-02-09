# mood_checker.py
"""
Трекер настрою з рекомендаціями та простою історією.
"""

import random
import json
import os
from datetime import datetime

HISTORY_FILE = "mood_history.json"

MOOD_RECOMMENDATIONS = {
    "втомлений": [
        "Зроби 10-хвилинну перерву з закритими очима",
        "Випий склянку води + легка прогулянка",
        "Лягти раніше сьогодні — сон важливіший за все",
        "Послухай спокійну музику або ASMR"
    ],
    "злий / роздратований": [
        "Дихальна вправа 4-7-8 (вдих 4с → затримка 7с → видих 8с)",
        "Побий подушку або зроби 20 віджимань",
        "Напиши все, що дратує, на папері і порви",
        "Послухай важкий рок або метал 5 хвилин"
    ],
    "щасливий / на підйомі": [
        "Зроби фото цього моменту або запиши голосове повідомлення собі",
        "Поділися гарним настроєм з кимось близьким",
        "Зроби щось приємне для іншої людини",
        "Заплануй маленьку нагороду на вечір"
    ],
    "нудьга": [
        "Відкрий нову гру, серіал або YouTube-канал",
        "Зроби 10-хвилинне прибирання — часто це піднімає настрій",
        "Напиши список з 10 речей, які ти хочеш спробувати",
        "Зателефонуй другу/друзі просто потеревенити"
    ],
    "тривога / неспокій": [
        "Запиши 3 речі, за які ти вдячний сьогодні",
        "Пограй у тетріс або іншу просту гру 5 хвилин",
        "Зроби вправу «5-4-3-2-1» (назви 5 речей, які бачиш...)",
        "Послухай білий шум або дощ"
    ],
    "мотивація на нулі": [
        "Почни з найменшої дії (наприклад 2-хвилинне правило)",
        "Подивись 1 коротке мотиваційне відео",
        "Згадай, чому ти це робиш — запиши одну причину",
        "Зроби список «перемог дня» навіть маленьких"
    ]
}

def load_mood_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_mood(mood: str):
    history = load_mood_history()
    entry = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "mood": mood
    }
    history.append(entry)
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history[-30:], f, ensure_ascii=False, indent=2)  # зберігаємо останні 30 записів

def show_history():
    history = load_mood_history()
    if not history:
        print("Історія настроїв порожня.")
        return

    print("\nОстанні записи настрою:")
    for entry in reversed(history[-8:]):
        print(f"{entry['date']} → {entry['mood']}")

def get_recommendations(mood: str):
    mood = mood.lower().strip()
    for key in MOOD_RECOMMENDATIONS:
        if key in mood or mood in key:
            return MOOD_RECOMMENDATIONS[key]
    return MOOD_RECOMMENDATIONS.get("нудьга", ["Зроби щось приємне для себе сьогодні"])

if __name__ == "__main__":
    print("Трекер настрою + рекомендації\n")
    print("Доступні настрої: втомлений, злий, щасливий, нудьга, тривога, мотивація на нулі")
    mood = input("Який у тебе зараз настрій? ").strip()

    if not mood:
        print("Настрій не вказано → вибрано випадковий")
        mood = random.choice(list(MOOD_RECOMMENDATIONS.keys()))

    recommendations = get_recommendations(mood)
    save_mood(mood)

    print(f"\nНастрій: {mood.capitalize()}")
    print("Ось кілька ідей, що можна зробити:")
    for i, tip in enumerate(recommendations, 1):
        print(f"  {i}. {tip}")

    print("\nІсторія останніх настроїв:")
    show_history()
