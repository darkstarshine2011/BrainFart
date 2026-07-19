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

This project is licensed under the **GNU AGPLv3** – see the [LICENSE](LICENSE) file.

---

## Credits

- **Original COW interpreter** – written by [DeepSeek](https://deepseek.com/) (AI Assistant).  
- **BrainFart language design & modifications** – by [darkstarshine2011](https://github.com/darkstarshine2011).  

---

---

# BrainFart – به فارسی

> *زبان برنامه‌نویسی که سادگی Brainfuck را با قدرت COW ترکیب می‌کند – حالا با دستورات تک‌کاراکتری!*

**BrainFart** یک زبان برنامه‌نویسی مبهم است که بهترین ایده‌های **Brainfuck** و **COW** را گرفته و در قالبی ساده ارائه می‌دهد.  
این زبان ۸ دستور کلاسیک Brainfuck (`><+-.,[]`) را حفظ کرده و چهار دستور اضافی (`^!&;`) از COW اضافه کرده است.

---

## دستورات

| نماد | معادل Brainfuck | توضیح |
|------|-----------------|--------|
| `>`  | `>`             | اشاره‌گر داده را به راست ببر |
| `<`  | `<`             | اشاره‌گر داده را به چپ ببر |
| `+`  | `+`             | مقدار سلول جاری را یک واحد افزایش بده |
| `-`  | `-`             | مقدار سلول جاری را یک واحد کاهش بده |
| `,`  | `,`             | یک کاراکتر از ورودی بخوان و در سلول جاری ذخیره کن |
| `.`  | `.`             | سلول جاری را به صورت کاراکتر ASCII چاپ کن |
| `[`  | `[`             | شروع حلقه – اگر سلول جاری صفر است، به `]` متناظر بپر |
| `]`  | `]`             | پایان حلقه – اگر سلول جاری غیرصفر است، به `[` متناظر برگرد |
| `^`  | *(جدید)*        | **مقدار** سلول جاری را به عنوان دستور اجرا کن |
| `!`  | *(جدید)*        | سلول جاری را صفر کن |
| `&`  | *(جدید)*        | کپی/پیست در رجیستر: اگر خالی است، سلول را در رجیستر کپی کن؛ وگرنه مقدار رجیستر را در سلول بریز |
| `;`  | *(جدید)*        | ورودی/خروجی شرطی: اگر سلول صفر است، یک کاراکتر بخوان؛ وگرنه یک کاراکتر چاپ کن |

همه‌ی کاراکترهای غیر از این لیست (فاصله، خط جدید، تب و ...) نادیده گرفته می‌شوند.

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

این پروژه تحت **GNU AGPLv3** مجوز دارد – فایل [LICENSE](LICENSE) را ببینید.

---

## قدردانی

- **اینترپرتر اصلی COW** – نوشته شده توسط [DeepSeek](https://deepseek.com/) (دستیار هوش مصنوعی).  
- **طراحی زبان BrainFart و تغییرات** – توسط [darkstarshine2011](https://github.com/darkstarshine2011).
