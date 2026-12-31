<div dir="rtl">

# 🔎 تیم تحقیق و گزارش‌نویسی هوشمند (Research Agents)

یک **سیستم چندعاملی (Multi-Agent)** که با دریافت یک موضوع، به‌صورت خودکار در وب تحقیق می‌کند، نتایج را تحلیل می‌کند، یک گزارش کامل به زبان فارسی می‌نویسد و کیفیت آن را کنترل می‌کند. اگر گزارش ضعیف باشد، ناظر آن را برای بازنویسی برمی‌گرداند.

## ✨ ویژگی‌ها

- 🤖 **چهار عامل تخصصی** با نقش‌های جدا: محقق، تحلیل‌گر، نویسنده و ناظر
- 🌐 **جستجوی واقعی وب** با Tool Calling و ذکر منابع در پایان تحقیق
- 🔁 **حلقه‌ی بازنویسی هوشمند**: ناظر گزارش را بررسی می‌کند و در صورت وجود ایراد، بازخورد دقیق به نویسنده می‌دهد
- 🧩 **مدیریت جریان کار با LangGraph** (گراف حالت‌دار و مسیریابی شرطی)
- 📐 **خروجی ساختاریافته** برای ناظر (Structured Output) با Pydantic
- 🎨 **رابط کاربری ساده و فارسی** با Streamlit، همراه با نمایش مرحله‌به‌مرحله‌ی کار تیم
- 🛡️ **سقف تلاش** برای جلوگیری از حلقه‌ی بی‌پایان و هزینه‌ی اضافی

## 🧠 معماری

```mermaid
flowchart LR
    A([شروع]) --> B[🔎 محقق]
    B --> C[📊 تحلیل‌گر]
    C --> D[✍️ نویسنده]
    D --> E[✅ ناظر]
    E -- تأیید شد یا ۳ بار نوشته شد --> F([پایان])
    E -- رد شد + بازخورد --> D
```

| عامل | وظیفه |
|------|-------|
| 🔎 **محقق** | با ابزار جستجوی وب اطلاعات جمع می‌کند و منابع را ذکر می‌کند |
| 📊 **تحلیل‌گر** | نتیجه‌گیری، فرصت‌ها، ریسک‌ها و روند آینده را بر اساس تحقیق استخراج می‌کند |
| ✍️ **نویسنده** | گزارش کامل (مقدمه، بدنه، نتیجه‌گیری) می‌نویسد و بازخورد ناظر را اعمال می‌کند |
| ✅ **ناظر** | کیفیت گزارش را می‌سنجد و خروجی `approved` و `feedback` می‌دهد |

### نحوه‌ی کار

1. **محقق** چند جستجوی مختلف در وب انجام می‌دهد (حداکثر ۴ دور) و نکته‌های کلیدی را با ذکر منابع می‌نویسد.
2. **تحلیل‌گر** فقط بر اساس تحقیق انجام‌شده تحلیل می‌کند و چیزی از خودش اضافه نمی‌کند.
3. **نویسنده** تحقیق و تحلیل را به یک گزارش منظم تبدیل می‌کند.
4. **ناظر** گزارش را با معیارهای ساختار، روانی فارسی، ارتباط با موضوع و کامل بودن می‌سنجد.
5. اگر رد شود، گزارش با بازخورد ناظر بازنویسی می‌شود. این چرخه حداکثر **۳ بار** تکرار می‌شود.

## 🛠️ تکنولوژی‌ها

- **Python 3**
- **LangGraph**: ساخت گراف عامل‌ها و مدیریت State
- **LangChain** و **langchain-google-genai**: اتصال به مدل زبانی و Tool Calling
- **Google Gemini API**: مدل زبانی
- **ddgs (DuckDuckGo Search)**: جستجوی وب بدون نیاز به کلید API
- **Pydantic**: خروجی ساختاریافته‌ی ناظر
- **Streamlit**: رابط کاربری
- **python-dotenv**: مدیریت امن کلید API

## 📁 ساختار پروژه

```
research-agents/
├── agents/
│   ├── researcher.py   # عامل محقق + ابزار جستجوی وب
│   ├── analyst.py      # عامل تحلیل‌گر
│   ├── writer.py       # عامل نویسنده
│   └── reviewer.py     # عامل ناظر (خروجی ساختاریافته)
├── graph.py            # تعریف گراف LangGraph و حلقه‌ی بازنویسی
├── llm.py              # نقطه‌ی مرکزی اتصال به مدل زبانی
├── app.py              # رابط کاربری Streamlit
├── requirements.txt    # وابستگی‌ها
├── .env                # کلید API (در گیت قرار نمی‌گیرد)
└── .gitignore
```

## 🚀 نصب و اجرا

**۱. دریافت پروژه**

```bash
git clone https://github.com/ArianGhaderi99/research-agents.git
cd research-agents
```

**۲. ساخت و فعال‌سازی محیط مجازی**

```bash
python -m venv venv

# ویندوز (PowerShell)
venv\Scripts\Activate.ps1

# لینوکس و مک
source venv/bin/activate
```

**۳. نصب وابستگی‌ها**

```bash
pip install -r requirements.txt
```

**۴. تنظیم کلید API**

از [Google AI Studio](https://aistudio.google.com/api-keys) یک کلید رایگان Gemini بگیرید. سپس فایلی به نام `.env` در ریشه‌ی پروژه بسازید:

```
GEMINI_API_KEY=YOUR_KEY
```

**۵. اجرای برنامه**

```bash
streamlit run app.py
```

برنامه روی `http://localhost:8501` باز می‌شود. موضوع را بنویسید و روی «شروع کن» بزنید.

## ⚙️ تنظیمات

| تنظیم | محل | توضیح |
|-------|-----|-------|
| `MODEL_NAME` | `llm.py` | نام مدل Gemini. اگر مدلی منسوخ شد، فقط همین یک خط را تغییر دهید |
| `MAX_WRITES` | `graph.py` | حداکثر تعداد نوشتن و بازنویسی گزارش (پیش‌فرض ۳) |
| `MAX_ROUNDS` | `agents/researcher.py` | حداکثر دورهای جستجوی وب (پیش‌فرض ۴) |

## ⚠️ محدودیت‌ها

- کیفیت تحقیق به نتایج جستجوی DuckDuckGo وابسته است.
- سهمیه‌ی رایگان Gemini محدودیت تعداد درخواست دارد.
- گزارش‌ها توسط مدل زبانی تولید می‌شوند و برای کارهای مهم باید با منابع بررسی شوند.

## 🔮 ایده‌های توسعه

- افزودن ابزارهای بیشتر (خواندن کامل صفحه‌ی وب، خواندن PDF)
- ذخیره‌ی تاریخچه‌ی گزارش‌ها و خروجی PDF
- اجرای موازی چند محقق برای زیرموضوع‌های مختلف
- ارزیابی خودکار کیفیت گزارش‌ها

## 👤 سازنده

**آرین قادری**
GitHub: [@ArianGhaderi99](https://github.com/ArianGhaderi99)

</div>

---

# 🔎 Research Agents: An Intelligent Research & Report-Writing Team

A **multi-agent system** that takes a topic, researches it on the web, analyzes the findings, writes a complete report in Persian, and quality-checks the result. If the report is not good enough, the reviewer sends it back for a rewrite.

## ✨ Features

- 🤖 **Four specialized agents** with distinct roles: Researcher, Analyst, Writer, and Reviewer
- 🌐 **Real web search** through Tool Calling, with sources cited at the end of the research
- 🔁 **Smart rewrite loop**: the reviewer evaluates the report and gives precise feedback to the writer when needed
- 🧩 **Workflow orchestration with LangGraph** (stateful graph with conditional routing)
- 📐 **Structured output** for the reviewer using Pydantic
- 🎨 **Clean Persian (RTL) UI** built with Streamlit, showing the team's progress step by step
- 🛡️ **Iteration caps** to prevent infinite loops and unnecessary API cost

## 🧠 Architecture

```mermaid
flowchart LR
    A([Start]) --> B[🔎 Researcher]
    B --> C[📊 Analyst]
    C --> D[✍️ Writer]
    D --> E[✅ Reviewer]
    E -- approved or 3 writes reached --> F([End])
    E -- rejected + feedback --> D
```

| Agent | Responsibility |
|-------|----------------|
| 🔎 **Researcher** | Gathers information using a web search tool and cites sources |
| 📊 **Analyst** | Extracts conclusions, opportunities, risks, and future trends from the research |
| ✍️ **Writer** | Writes the full report (introduction, body, conclusion) and applies reviewer feedback |
| ✅ **Reviewer** | Evaluates report quality and returns a structured `approved` flag and `feedback` |

### How it works

1. The **Researcher** runs several web searches (up to 4 rounds) and writes key findings with cited sources.
2. The **Analyst** analyzes only what the research contains, without adding outside claims.
3. The **Writer** turns research and analysis into a well-structured report.
4. The **Reviewer** scores the report on structure, language fluency, relevance, and completeness.
5. If rejected, the report is rewritten using the reviewer's feedback. This cycle repeats **at most 3 times**.

## 🛠️ Tech Stack

- **Python 3**
- **LangGraph**: agent graph and state management
- **LangChain** and **langchain-google-genai**: LLM integration and Tool Calling
- **Google Gemini API**: language model
- **ddgs (DuckDuckGo Search)**: web search with no API key required
- **Pydantic**: structured reviewer output
- **Streamlit**: user interface
- **python-dotenv**: secure API key handling

## 📁 Project Structure

```
research-agents/
├── agents/
│   ├── researcher.py   # Researcher agent + web search tool
│   ├── analyst.py      # Analyst agent
│   ├── writer.py       # Writer agent
│   └── reviewer.py     # Reviewer agent (structured output)
├── graph.py            # LangGraph definition and rewrite loop
├── llm.py              # Central LLM connection
├── app.py              # Streamlit UI
├── requirements.txt    # Dependencies
├── .env                # API key (never committed)
└── .gitignore
```

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/ArianGhaderi99/research-agents.git
cd research-agents
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Linux / macOS
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure your API key**

Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/api-keys), then create a `.env` file in the project root:

```
GEMINI_API_KEY=YOUR_KEY
```

**5. Run the app**

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`. Enter a topic and click the start button.

## ⚙️ Configuration

| Setting | Location | Description |
|---------|----------|-------------|
| `MODEL_NAME` | `llm.py` | Gemini model name. If a model is deprecated, change only this line |
| `MAX_WRITES` | `graph.py` | Maximum number of write/rewrite cycles (default 3) |
| `MAX_ROUNDS` | `agents/researcher.py` | Maximum web search rounds (default 4) |

## ⚠️ Limitations

- Research quality depends on DuckDuckGo search results.
- The free Gemini tier has request rate limits.
- Reports are LLM-generated and should be verified against the sources for important use.

## 🔮 Future Improvements

- More tools (full web page reader, PDF reader)
- Report history and PDF export
- Parallel researchers for different sub-topics
- Automated report quality evaluation

## 👤 Author

**Arian Ghaderi**
GitHub: [@ArianGhaderi99](https://github.com/ArianGhaderi99)
