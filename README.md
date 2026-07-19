# BrainFart

> *The language that combines the simplicity of Brainfuck with the power of COW – now with single‑character commands!*

**BrainFart** is an esoteric programming language that takes the best ideas from **Brainfuck** and **COW** and wraps them in a clean, minimalist syntax.  
It keeps the classic 8 Brainfuck commands (`><+-.,[]`) and adds four extra instructions (`^!&;`) borrowed from COW – so you can write more expressive programs without the cow‑noise.

---

## Commands

| Symbol | Brainfuck equivalent | Description |
|--------|----------------------|-------------|
| `>`    | `>`                  | Move the data pointer to the right |
| `<`    | `<`                  | Move the data pointer to the left |
| `+`    | `+`                  | Increment the current cell |
| `-`    | `-`                  | Decrement the current cell |
| `,`    | `,`                  | Read one character from stdin and store its ASCII value in the current cell |
| `.`    | `.`                  | Print the current cell as an ASCII character |
| `[`    | `[`                  | Loop start – jump past the matching `]` if the current cell is zero |
| `]`    | `]`                  | Loop end – jump back to the matching `[` if the current cell is non‑zero |
| `^`    | *(new)*              | Execute the **value** of the current cell as a command |
| `!`    | *(new)*              | Set the current cell to zero |
| `&`    | *(new)*              | Copy/Paste register: if empty, copy current cell into register; otherwise paste register into cell |
| `;`    | *(new)*              | Conditional I/O: if current cell is zero, read a character; otherwise print a character |

All characters that are not in this list (spaces, newlines, tabs, etc.) are ignored.

---

## VS Code Language Support 🎨

This repository includes an official VS Code extension (`brainfart-vscode`) that adds custom **file icons** (featuring our cool cat logo) and **syntax highlighting** for `.brainfart` files.

### How to Install:
1. Download or copy the `brainfart-vscode` folder from this repository.
2. Paste it into your VS Code extensions directory:
   - **Windows:** `C:\Users\YourUsername\.vscode\extensions`
   - **Linux/macOS:** `~/.vscode/extensions`
3. Restart or reload VS Code.
4. **Enable the File Icons:** Press `Ctrl + Shift + P` (or `Cmd + Shift + P` on Mac), type `File Icon Theme`, select it, and choose **BrainFart Icons** from the list. Your code is now beautifully colored and recognized!

---

## Running Programs

The interpreter is available as a **single-file executable** (`brainfart.exe`) in the repository.  
Just run it with your source file (extension: `.brainfart`):

```bash
brainfart.exe program.brainfart

```

On Linux/macOS, you can use the Python script directly:

```bash
python brainfart.py program.brainfart

```

---

## Example – Hello World

Create `hello.brainfart`:

```
++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++.

```

Run it:

```bash
brainfart.exe hello.brainfart

```

Output: `Hello World!`

---

## License

This project is licensed under the **GNU AGPLv3** – see the [LICENSE](https://www.google.com/search?q=LICENSE) file.

---

## Credits

* **Original COW interpreter** – written by [DeepSeek](https://deepseek.com/) (AI Assistant).
* **VS Code Extension Development** – built by [Gemini](https://gemini.google.com/) (AI Assistant).
* **BrainFart language design, extension & modifications** – by [darkstarshine2011](https://github.com/darkstarshine2011).

---

---

# BrainFart – به فارسی

> *زبان برنامه‌نویسی که سادگی Brainfuck را با قدرت COW ترکیب می‌کند – حالا با دستورات تک‌کاراکتری!*

**BrainFart** یک زبان برنامه‌نویسی مبهم است که بهترین ایده‌های **Brainfuck** و **COW** را گرفته و در قالبی ساده ارائه می‌دهد.

این زبان ۸ دستور کلاسیک Brainfuck (`><+-.,[]`) را حفظ کرده و چهار دستور اضافی (`^!&;`) از COW اضافه کرده است.

---

## دستورات

| نماد | معادل Brainfuck | توضیح |
| --- | --- | --- |
| `>` | `>` | اشاره‌گر داده را به راست ببر |
| `<` | `<` | اشاره‌گر داده را به چپ ببر |
| `+` | `+` | مقدار سلول جاری را یک واحد افزایش بده |
| `-` | `-` | مقدار سلول جاری را یک واحد کاهش بده |
| `,` | `,` | یک کاراکتر از ورودی بخوان و در سلول جاری ذخیره کن |
| `.` | `.` | سلول جاری را به صورت کاراکتر ASCII چاپ کن |
| `[` | `[` | شروع حلقه – اگر سلول جاری صفر است، به `]` متناظر بپر |
| `]` | `]` | پایان حلقه – اگر سلول جاری غیرصفر است، به `[` متناظر برگرد |
| `^` | *(جدید)* | **مقدار** سلول جاری را به عنوان دستور اجرا کن |
| `!` | *(جدید)* | سلول جاری را صفر کن |
| `&` | *(جدید)* | کپی/پیست در رجیستر: اگر خالی است، سلول را در رجیستر کپی کن؛ وگرنه مقدار رجیستر را در سلول بریز |
| `;` | *(جدید)* | ورودی/خروجی شرطی: اگر سلول صفر است، یک کاراکتر بخوان؛ وگرنه یک کاراکتر چاپ کن |

همه‌ی کاراکترهای غیر از این لیست (فاصله، خط جدید، تب و ...) نادیده گرفته می‌شوند.

---

## پشتیبانی در VS Code 🎨

این مخزن شامل یک افزونه رسمی برای وی‌اس‌کد (`brainfart-vscode`) است که **آیکون اختصاصی فایل** (با لوگوی گربه جذابمون) و **رنگ‌آمیزی متمایز دستورات (Syntax Highlighting)** را برای فایل‌های `.brainfart` اضافه می‌کند.

### راهنمای نصب افزونه:

۱. پوشه `brainfart-vscode` را از این ریپازیتوری دانلود یا کپی کنید.
۲. آن را در مسیر افزونه‌های VS Code خود پیست کنید:

* **ویندوز:** `C:\Users\YourUsername\.vscode\extensions`
* **لینوکس و مک:** `~/.vscode/extensions`
۳. یک‌بار محیط VS Code را ببندید و باز کنید.
۴. **فعال‌سازی آیکون گربه:** دکمه‌های `Ctrl + Shift + P` را بزنید، عبارت `File Icon Theme` را سرچ کنید و از لیست باز شده، گزینه **BrainFart Icons** را انتخاب کنید تا افزونه کاملاً فعال شود.

---

## اجرای برنامه‌ها

یک فایل اجرایی تک‌فایلی به نام `brainfart.exe` در مخزن موجود است.

کافی است آن را با فایل منبع خود (پسوند `.brainfart`) اجرا کنید:

```bash
brainfart.exe program.brainfart

```

در لینوکس/مک می‌توانید از اسکریپت پایتون استفاده کنید:

```bash
python brainfart.py program.brainfart

```

---

## مثال – Hello World

فایل `hello.brainfart` را بسازید:

```
++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++.

```

اجرا کنید:

```bash
brainfart.exe hello.brainfart

```

خروجی: `Hello World!`

---

## مجوز

این پروژه تحت **GNU AGPLv3** مجوز دارد – فایل [LICENSE](https://www.google.com/search?q=LICENSE) را ببینید.

---

## قدردانی

* **اینترپرتر اصلی COW** – نوشته شده توسط [DeepSeek](https://deepseek.com/) (دستیار هوش مصنوعی).
* **توسعه افزونه VS Code** – توسعه داده شده توسط [Gemini](https://gemini.google.com/) (دستیار هوش مصنوعی).
* **طراحی زبان BrainFart، افزونه وی‌اس‌کد و تغییرات** – توسط [darkstarshine2011](https://github.com/darkstarshine2011).

