from llm import get_llm


def analyst(topic: str, research: str) -> str:
    llm = get_llm(temperature=0.3)

    prompt = f"""تو یک تحلیل‌گر ارشد هستی.
بر اساس اطلاعات تحقیق‌شده‌ی زیر، تحلیل کن و این موارد را به فارسی بنویس:
۱. مهم‌ترین نتیجه‌گیری‌ها
۲. فرصت‌ها
۳. چالش‌ها و ریسک‌ها
۴. پیش‌بینی روند آینده

فقط بر اساس اطلاعات داده‌شده تحلیل کن و چیزی از خودت اضافه نکن.

موضوع: {topic}

اطلاعات تحقیق:
{research}
"""

    response = llm.invoke(prompt)
    return response.text