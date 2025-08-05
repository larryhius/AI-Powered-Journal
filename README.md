# 📝 AI-Powered Minimal Journal

A clean, minimal, and elegant journaling app built with **Streamlit**. Write daily entries, track your mood, get AI-powered summaries and insights, and enjoy a beautiful, distraction-free experience.

---

## Features

- **Add, Edit, and Delete Entries**  
  Capture your thoughts, edit them anytime, and keep your journal tidy.

- **AI Summaries & Sentiment Analysis**  
  Each entry is summarized and analyzed for mood (positive, negative, neutral).

- **Search & Filter**  
  Quickly find entries by keyword or date.

- **Mood Analytics**  
  Visualize your mood trends over time with interactive charts.

- **Minimal & Elegant UI**  
  Custom color palette for a modern, calming look.

---

## Screenshots

<img width="1919" height="703" alt="image" src="https://github.com/user-attachments/assets/fbd207fe-b917-4bc0-bd57-bf85f189d6df" />


---

## Getting Started

### 1. Clone this repo

```sh
git clone https://github.com/yourusername/minimal-journal.git
cd minimal-journal
```

### 2. Install requirements

```sh
pip install -r requirements.txt
```

### 3. Run the app

```sh
streamlit run app.py
```

## Project Structure

```
├── app.py                 # Main Streamlit app
├── journal.py             # Journal data model
├── journal_entry.py       # Journal entry class
├── ai_analyzer.py         # AI-powered summarization & sentiment
├── requirements.txt       # Python dependencies
├── .streamlit/
│   └── config.toml        # Streamlit theme configuration
└── README.md              # This file
```

---

## Customization

- **Palette:** Easily change colors in `app.py` and `.streamlit/config.toml`.
- **AI Model:** Swap out the AI summarization backend in `ai_analyzer.py` for other models if you wish.
- **Features:** Add tagging, export, calendar view, or authentication as you need.

---

**Made with ❤️ using [Streamlit](https://streamlit.io/) and AI.**
