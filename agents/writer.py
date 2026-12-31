from llm import get_llm


def writer(topic: str, research: str, analysis: str, feedback: str = "") -> str:
    llm = get_llm(temperature=0.7)

    feedback_part = ""
    if feedback:
        feedback_part = f"""
نسخه‌ی قبلی گزارش این بازخوردها را گرفته است. حتماً آن‌ها را اصلاح کن:
{feedback}
"""

    prompt = f"""تو یک نویسنده‌ی حرفه‌ای گزارش هستی.
با استفاده از تحقیق و تحلیل زیر، یک گزارش کامل، روان و منظم به فارسی بنویس.
گزارش باید شامل مقدمه، بدنه‌ی اصلی با عنوان‌های مشخص و نتیجه‌گیری باشد.
فقط از اطلاعات داده‌شده استفاده کن.
{feedback_part}
موضوع: {topic}

تحقیق:
{research}

تحلیل:
{analysis}
"""

    response = llm.invoke(prompt)
    return response.text