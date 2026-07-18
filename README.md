# ⌨️ CPM & CPS Tester

A simple desktop app built with Python's **Tkinter** to test your **Clicks Per Minute (CPM)** and **Clicks Per Second (CPS)**. Click the button as fast as you can before the timer runs out and see your score!

---

## 🎯 Motive

This project was built to learn the **basics of Tkinter** — creating windows, labels, buttons, handling button clicks, and updating the GUI in real time using `root.after()` instead of blocking the interface.

---

## 🛠️ Built With

- **Python 3**
- **Tkinter** — GUI library
- **time** — timing logic

---

## 🚀 How It Works

1. Run the script
2. Choose whether you want to test **CPM** or **CPS**
3. A window opens with a **Click Me** button
4. Click as fast as you can — the timer starts on your first click
5. When time runs out, your final score is displayed!

---

## 📦 Installation & Usage

No extra installation needed — Tkinter comes built-in with Python.

```bash
python cpm_cps_tester.py
```

---

## 🧠 What I Learned

- Creating and managing a Tkinter window (`Tk()`, `geometry()`, `title()`)
- Adding widgets: `Label`, `Button`
- Handling button clicks with `command=`
- Updating widget text dynamically with `.config()`
- Running a **non-blocking timer** using `root.after()` instead of `time.sleep()`
- Using `global` variables to track state across functions

---

## 🚧 Future Improvements

- Add a **Restart** button
- Let user choose custom test duration
- Show high score / best attempt
- Add sound effects on click

---

## 📝 License

Open source — feel free to use, modify, and learn from it!

---

This project was made for Games like Minecraft where users usually focus on increasing their cps :D
**Made while learning Tkinter** 🐍
