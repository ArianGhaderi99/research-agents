from ddgs import DDGS
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.tools import tool

from llm import get_llm

MAX_ROUNDS = 4


@tool
def search_web(query: str) -> str:
    """Search the web for up-to-date information. Input is a search query."""
    try:
        results = DDGS().text(query, max_results=5)
    except Exception as e:
        return f"خطا در جستجو: {e}"

    if not results:
        return "نتیجه‌ای پیدا نشد."

    return "\n\n".join(
        f"عنوان: {r['title']}\nآدرس: {r['href']}\nخلاصه: {r['body']}"
        for r in results
    )


def researcher(topic: str) -> str:
    llm = get_llm(temperature=0.2).bind_tools([search_web])

    messages = [
        HumanMessage(
            content=f"""تو یک محقق دقیق و باهوش هستی.
درباره‌ی موضوع زیر، با ابزار search_web در وب جستجو کن (چند جستجوی مختلف با عبارت‌های متفاوت).
برای جستجو می‌توانی از عبارت‌های انگلیسی هم استفاده کنی.
در پایان، مهم‌ترین اطلاعات و واقعیت‌ها را به شکل نکته‌های کوتاه و مرتب و فقط به زبان فارسی بنویس.
فقط از اطلاعاتی که در نتایج جستجو دیده‌ای استفاده کن و اگر مطمئن نیستی، صریح بگو.
در انتها بخشی به نام «منابع» بگذار و آدرس سایت‌هایی را که استفاده کردی بنویس.

موضوع: {topic}"""
        )
    ]

    for _ in range(MAX_ROUNDS):
        response = llm.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            return response.text

        for call in response.tool_calls:
            result = search_web.invoke(call["args"])
            messages.append(ToolMessage(content=result, tool_call_id=call["id"]))

    messages.append(
        HumanMessage(content="حالا بر اساس نتایج جمع‌آوری‌شده، تحقیق نهایی را بنویس.")
    )
    return llm.invoke(messages).text