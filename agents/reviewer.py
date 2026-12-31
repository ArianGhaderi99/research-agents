from pydantic import BaseModel, Field

from llm import get_llm


class Review(BaseModel):
    approved: bool = Field(description="آیا گزارش از نظر کیفیت قابل قبول است؟")
    feedback: str = Field(description="بازخورد مشخص برای بهبود گزارش، به فارسی")


def reviewer(topic: str, report: str) -> Review:
    llm = get_llm(temperature=0.0).with_structured_output(Review)

    prompt = f"""تو یک ناظر کیفیت سخت‌گیر ولی منصف هستی.
گزارش زیر را درباره‌ی موضوع داده‌شده بررسی کن.
معیارها: ساختار منظم (مقدمه، بدنه، نتیجه‌گیری)، روان بودن فارسی، مرتبط بودن با موضوع، کامل بودن و نداشتن ادعای بی‌پشتوانه.
اگر گزارش خوب است approved را true کن و اگر ایراد جدی دارد false کن و در feedback دقیقاً بگو چه چیزی باید اصلاح شود.

موضوع: {topic}

گزارش:
{report}
"""

    return llm.invoke(prompt)