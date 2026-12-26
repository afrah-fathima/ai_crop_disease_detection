"""Simple multilingual starter guidance. Extend with locally verified crop-specific advice."""

TRANSLATIONS = {
    "English": {
        "title": "General guidance",
        "steps": [
            "Isolate visibly affected leaves or plants where practical and avoid handling healthy plants immediately afterward.",
            "Remove fallen or severely affected plant material and dispose of it safely; do not add diseased material to ordinary compost.",
            "Keep foliage dry where possible, water near the soil, and improve spacing and airflow.",
            "Clean pruning tools between plants. Check nearby plants regularly for spreading symptoms.",
            "Before using any pesticide or fungicide, identify the crop and disease locally and follow the product label and local agricultural guidance.",
        ],
        "note": "This model label is a screening result, not a confirmed diagnosis."
    },
    "Hindi": {
        "title": "सामान्य सलाह",
        "steps": [
            "जहाँ संभव हो, प्रभावित पत्तियों या पौधों को स्वस्थ पौधों से अलग रखें।",
            "गिरी हुई या बहुत अधिक प्रभावित पत्तियों को सुरक्षित तरीके से हटाएँ।",
            "पत्तियों को लंबे समय तक गीला रहने से बचाएँ और पौधों के बीच पर्याप्त हवा आने दें।",
            "औज़ारों को पौधों के बीच साफ़ करें और आसपास के पौधों की नियमित जाँच करें।",
            "किसी भी दवा का उपयोग करने से पहले स्थानीय कृषि विशेषज्ञ से रोग की पुष्टि करें और उत्पाद के निर्देशों का पालन करें।",
        ],
        "note": "यह मॉडल का प्रारंभिक अनुमान है, पक्की बीमारी की पुष्टि नहीं।"
    },
    "Malayalam": {
        "title": "പൊതുവായ നിർദേശങ്ങൾ",
        "steps": [
            "കഴിയുമെങ്കിൽ രോഗലക്ഷണമുള്ള ഇലകളെയും ചെടികളെയും ആരോഗ്യകരമായ ചെടികളിൽ നിന്ന് വേർതിരിക്കുക.",
            "വീണതോ ഗുരുതരമായി ബാധിച്ചതോ ആയ ഇലകൾ സുരക്ഷിതമായി നീക്കം ചെയ്യുക.",
            "ഇലകൾ ദീർഘനേരം നനഞ്ഞിരിക്കാതിരിക്കാൻ ശ്രദ്ധിക്കുക; ചെടികൾക്കിടയിൽ വായുസഞ്ചാരം ഉറപ്പാക്കുക.",
            "ചെടികൾക്കിടയിൽ ഉപയോഗിക്കുന്ന ഉപകരണങ്ങൾ വൃത്തിയാക്കുക; സമീപത്തെ ചെടികൾ പരിശോധിക്കുക.",
            "കീടനാശിനിയോ കുമിൾനാശിനിയോ ഉപയോഗിക്കുന്നതിന് മുമ്പ് പ്രാദേശിക കൃഷി വിദഗ്ധനോട് രോഗം സ്ഥിരീകരിച്ച് ലേബൽ നിർദേശങ്ങൾ പാലിക്കുക.",
        ],
        "note": "ഇത് മോഡലിന്റെ പ്രാഥമിക സൂചന മാത്രമാണ്; സ്ഥിരീകരിച്ച രോഗനിർണയം അല്ല."
    },
    "Urdu": {
        "title": "عمومی رہنمائی",
        "steps": [
            "ممکن ہو تو متاثرہ پتوں یا پودوں کو صحت مند پودوں سے الگ رکھیں۔",
            "گِرے ہوئے یا شدید متاثرہ پتوں کو محفوظ طریقے سے ہٹا دیں۔",
            "پتوں کو زیادہ دیر گیلا رہنے سے بچائیں اور پودوں کے درمیان ہوا کی آمدورفت بہتر رکھیں۔",
            "پودوں کے درمیان استعمال ہونے والے اوزار صاف کریں اور آس پاس کے پودوں کو باقاعدگی سے دیکھیں۔",
            "کسی دوا کے استعمال سے پہلے مقامی زرعی ماہر سے بیماری کی تصدیق کریں اور مصنوعات کی ہدایات پر عمل کریں۔",
        ],
        "note": "یہ ماڈل کا ابتدائی اندازہ ہے، حتمی تشخیص نہیں۔"
    },
}


def get_advice(class_label: str, language: str = "English") -> str:
    content = TRANSLATIONS.get(language, TRANSLATIONS["English"])
    readable = class_label.replace("___", " — ").replace("_", " ")
    lines = [f"**{content['title']} — {readable}**", ""]
    lines.extend([f"{i}. {step}" for i, step in enumerate(content["steps"], 1)])
    lines.extend(["", f"*{content['note']}*"])
    return "\n".join(lines)
