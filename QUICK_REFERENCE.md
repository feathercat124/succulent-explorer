# 🌵 Quick Reference Card - Commands You'll Use

Print this out and keep it by your computer! 📋

---

## The 4 Most Important Commands

### 1️⃣ Turn on your virtual environment (do this FIRST every time!)
```bash
source .venv/bin/activate
```
✔️ Look for `(.venv)` at the start of your line

### 2️⃣ Install tools (only do this once)
```bash
pip install -r requirements.txt
```

### 3️⃣ Start your website 🚀
```bash
streamlit run app.py
```
Then open: `http://localhost:8501`

### 4️⃣ Stop your website
```
Press: Ctrl + C
```

---

## If Something Goes Wrong 🆘

**"(.venv) is missing?"**
→ Type: `source .venv/bin/activate`

**"Command not found?"**
→ Are you in the right folder? Check your path!

**"Port already in use?"**
→ Stop the website with Ctrl+C, then try again

**"Website won't load?"**
→ Check that `streamlit run app.py` is still running in Terminal

---

## Editing Your Plants 🌿

1. Open `data/succulents.json` in VS Code
2. Add a new plant (copy one, change the info)
3. Save the file (Cmd+S)
4. Website updates automatically!

**Plant template:**
```json
{
  "name": "Plant Name",
  "fact": "Fun fact here!",
  "image_url": "link to picture"
}
```

---

## Your Website Parts Explained

| Part | What it does |
|------|-------------|
| `app.py` | The brain of the website - tells it what to show |
| `requirements.txt` | The shopping list of tools we need |
| `data/succulents.json` | The database of all your plants 🌵 |
| `.venv` | Secret folder with all our tools |

---

## Remember!

✅ Keep Terminal open while your website runs
✅ Use Ctrl+C to stop (then you can run it again)
✅ Save files with Cmd+S
✅ When in doubt, ask for help!

---

**Happy coding! You got this!** 🚀💚
