"""Structured lessons: (word, meaning, pronunciation, funny tip). Add more languages freely!"""

# Beginner -> fluent roadmap. The AI generates lessons for each topic at that level.
ROADMAP = {
    "A1 Beginner": ["greetings", "numbers", "food and drinks", "family", "colors and animals"],
    "A2 Elementary": ["shopping", "directions", "daily routine", "weather", "past events"],
    "B1 Intermediate": ["travel and transport", "health and doctor", "work and office", "opinions", "future plans"],
    "B2 Upper-Intermediate": ["news and current events", "debating", "job interviews", "idioms and slang", "storytelling"],
    "C1 Advanced": ["culture and humor", "business negotiation", "formal writing", "proverbs", "regional dialects"],
    "C2 Fluent": ["native-speed conversation", "literature and poetry", "wordplay and puns", "public speaking", "nuance and tone"],
}

SCENARIOS = ["Free talk (anything!)", "Casual chat", "Ordering at a restaurant", "Bargaining at a market", "Job interview",
             "Asking for directions", "Making friends at a party", "Doctor visit", "Business meeting",
             "Tell me a story", "Explain idioms & slang", "Debate: tea vs coffee", "Debate: social media"]

def _g(group, items):
    return {k: {"name": n, "flag": f, "code": c, "group": group} for k, n, f, c in items}


LANGUAGES = {}
LANGUAGES.update(_g("🇮🇳 Indian", [
    ("hindi", "Hindi", "🇮🇳", "hi-IN"), ("bengali", "Bengali", "🇮🇳", "bn-IN"),
    ("telugu", "Telugu", "🇮🇳", "te-IN"), ("marathi", "Marathi", "🇮🇳", "mr-IN"),
    ("tamil", "Tamil", "🇮🇳", "ta-IN"), ("urdu", "Urdu", "🇮🇳", "ur-IN"),
    ("gujarati", "Gujarati", "🇮🇳", "gu-IN"), ("kannada", "Kannada", "🇮🇳", "kn-IN"),
    ("odia", "Odia", "🇮🇳", "or-IN"), ("malayalam", "Malayalam", "🇮🇳", "ml-IN"),
    ("punjabi", "Punjabi", "🇮🇳", "pa-IN"), ("assamese", "Assamese", "🇮🇳", "as-IN"),
    ("maithili", "Maithili", "🇮🇳", "mai-IN"), ("santali", "Santali", "🇮🇳", "sat-IN"),
    ("kashmiri", "Kashmiri", "🇮🇳", "ks-IN"), ("nepali", "Nepali", "🇳🇵", "ne-NP"),
    ("sindhi", "Sindhi", "🇮🇳", "sd-IN"), ("konkani", "Konkani", "🇮🇳", "kok-IN"),
    ("dogri", "Dogri", "🇮🇳", "doi-IN"), ("manipuri", "Manipuri (Meitei)", "🇮🇳", "mni-IN"),
    ("bodo", "Bodo", "🇮🇳", "brx-IN"), ("sanskrit", "Sanskrit", "🇮🇳", "sa-IN"),
]))
LANGUAGES.update(_g("🌍 International", [
    ("english", "English", "🇬🇧", "en-US"), ("spanish", "Spanish", "🇪🇸", "es-ES"),
    ("french", "French", "🇫🇷", "fr-FR"), ("german", "German", "🇩🇪", "de-DE"),
    ("japanese", "Japanese", "🇯🇵", "ja-JP"), ("korean", "Korean", "🇰🇷", "ko-KR"),
    ("chinese", "Chinese (Mandarin)", "🇨🇳", "zh-CN"), ("arabic", "Arabic", "🇸🇦", "ar-SA"),
    ("portuguese", "Portuguese", "🇧🇷", "pt-BR"), ("russian", "Russian", "🇷🇺", "ru-RU"),
    ("italian", "Italian", "🇮🇹", "it-IT"), ("turkish", "Turkish", "🇹🇷", "tr-TR"),
    ("dutch", "Dutch", "🇳🇱", "nl-NL"), ("swedish", "Swedish", "🇸🇪", "sv-SE"),
    ("norwegian", "Norwegian", "🇳🇴", "nb-NO"), ("danish", "Danish", "🇩🇰", "da-DK"),
    ("finnish", "Finnish", "🇫🇮", "fi-FI"), ("greek", "Greek", "🇬🇷", "el-GR"),
    ("hebrew", "Hebrew", "🇮🇱", "he-IL"), ("persian", "Persian (Farsi)", "🇮🇷", "fa-IR"),
    ("thai", "Thai", "🇹🇭", "th-TH"), ("vietnamese", "Vietnamese", "🇻🇳", "vi-VN"),
    ("indonesian", "Indonesian", "🇮🇩", "id-ID"), ("malay", "Malay", "🇲🇾", "ms-MY"),
    ("filipino", "Filipino (Tagalog)", "🇵🇭", "fil-PH"), ("sinhala", "Sinhala", "🇱🇰", "si-LK"),
    ("polish", "Polish", "🇵🇱", "pl-PL"), ("ukrainian", "Ukrainian", "🇺🇦", "uk-UA"),
    ("czech", "Czech", "🇨🇿", "cs-CZ"), ("romanian", "Romanian", "🇷🇴", "ro-RO"),
    ("hungarian", "Hungarian", "🇭🇺", "hu-HU"), ("swahili", "Swahili", "🇰🇪", "sw-KE"),
    ("latin", "Latin", "🏛️", "la"),
]))

# language -> list of cards
LESSONS = {
    "hindi": [
        ("नमस्ते", "Hello", "na-mas-tay", "Say it with folded hands. Instant respect!"),
        ("धन्यवाद", "Thank you", "dhun-ya-vaad", "Sounds like 'done, yeah, wad' - you're done, yeah, thanks!"),
        ("पानी", "Water", "paa-nee", "Say 'paani puri' and you'll never forget it."),
        ("खाना", "Food", "khaa-naa", "The most important word in any language."),
        ("दोस्त", "Friend", "dohst", "Sounds like 'toast' - friends are toast-y warm."),
    ],
    "tamil": [
        ("வணக்கம்", "Hello", "va-nak-kam", "Say it like you're greeting a king."),
        ("நன்றி", "Thank you", "nan-dri", "'Nandri' - think 'nan' bread, grateful for bread!"),
        ("தண்ணீர்", "Water", "than-neer", "'Thanni' - sounds like 'thirsty'."),
        ("சாப்பாடு", "Meal", "saap-paa-du", "Sounds like 'sap' + 'padu' - eat until you flop."),
        ("நண்பன்", "Friend", "nan-ban", "'Nanban' - your bestie."),
    ],
    "telugu": [
        ("నమస్కారం", "Hello", "na-mas-kaa-ram", "Long word, short smile."),
        ("ధన్యవాదాలు", "Thank you", "dhan-ya-vaa-daa-lu", "Practice before the biryani arrives."),
        ("నీళ్ళు", "Water", "nee-llu", "'Neellu' - sounds like 'knee-loo'. Water your knees!"),
        ("అన్నం", "Rice", "an-nam", "'Annam' - sounds like 'a name' - rice has a name!"),
        ("స్నేహితుడు", "Friend", "snay-hi-tu-du", "Say it fast to impress friends."),
    ],
    "bengali": [
        ("নমস্কার", "Hello", "no-mosh-kar", "Add a smile for free."),
        ("ধন্যবাদ", "Thank you", "don-no-baad", "Don't know 'baad' (bad) - just thank!"),
        ("জল", "Water", "jol", "Short and wet."),
        ("মাছ", "Fish", "maach", "Bengalis love it. Remember: 'much fish'."),
        ("বন্ধু", "Friend", "bon-dhu", "'Bondhu' - bond-do!"),
    ],
    "spanish": [
        ("Hola", "Hello", "oh-la", "The 'h' is silent, like a ninja."),
        ("Gracias", "Thank you", "grah-see-as", "Grace-yas: be graceful!"),
        ("Agua", "Water", "ah-gwa", "Aqua-man's cousin."),
        ("Amigo", "Friend", "ah-mee-go", "A-me-go! Me and my friend, go!"),
        ("Gato", "Cat", "gah-toh", "Gato = cat. Cats are the best boss."),
    ],
    "french": [
        ("Bonjour", "Hello", "bon-zhoor", "Bon + jour = good day."),
        ("Merci", "Thank you", "mehr-see", "Sounds like 'mercy' - have mercy, thanks!"),
        ("Eau", "Water", "oh", "Three letters, one sound. Efficient!"),
        ("Fromage", "Cheese", "fro-mahzh", "The most important French word."),
        ("Ami", "Friend", "ah-mee", "Like Spanish 'amigo' but lazier."),
    ],
    "japanese": [
        ("こんにちは", "Hello", "kon-ni-chi-wa", "Kon-nichi-wa: 'con, knee, chee, wah!'"),
        ("ありがとう", "Thank you", "a-ri-ga-toh", "'Arigato' - Mr. Roboto's cousin."),
        ("みず", "Water", "mi-zu", "Mizu - 'me, zoo' - splash at the zoo."),
        ("ねこ", "Cat", "ne-ko", "Neko - meow in Japanese."),
        ("ともだち", "Friend", "to-mo-da-chi", "To-mo-da-chi: 'to more dachis'."),
    ],
    "german": [
        ("Hallo", "Hello", "hah-loh", "Easy! Same as English."),
        ("Danke", "Thank you", "dahn-keh", "Sounds like 'donkey' - thank-you, donkey!"),
        ("Wasser", "Water", "vah-sser", "'Vasser' - like 'wasser-bottle'."),
        ("Freund", "Friend", "froynd", "Sounds like 'friend' wearing a hat."),
        ("Katze", "Cat", "kaht-seh", "Cats say 'katze' when they sneeze."),
    ],
}
