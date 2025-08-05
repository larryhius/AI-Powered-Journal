import streamlit as st
from journal import Journal
from journal_entry import JournalEntry
from ai_analyzer import AIAnalyzer
import pandas as pd
import altair as alt
from datetime import datetime

# Minimal & Elegant palette
palette = {
    "background": "#FAFAFA",
    "sidebar": "#F0F0F0",
    "primary": "#5C6BC0",
    "accent": "#3949AB",
    "positive": "#43A047",
    "negative": "#E53935",
    "neutral": "#BDBDBD",
    "text": "#212121",
}

sentiment_colors = {
    "Positive": palette["positive"],
    "Negative": palette["negative"],
    "Neutral": palette["neutral"],
}

# Inject custom CSS for UI elements
st.markdown(f"""
<style>
    .reportview-container, .main, body {{
        background-color: {palette['background']};
        color: {palette['text']};
    }}
    .stSidebar {{
        background-color: {palette['sidebar']} !important;
    }}
    .stTabs [role="tablist"] {{
        background-color: {palette['sidebar']};
        border-radius: 10px;
        padding: 5px;
    }}
    .stTabs [role="tab"] {{
        background-color: {palette['background']};
        color: {palette['accent']};
        border-radius: 5px;
        margin-right: 5px;
        font-weight: bold;
        border: 1px solid {palette['primary']};
    }}
    .stTabs [aria-selected="true"] {{
        background-color: {palette['primary']};
        color: white;
        border: 2px solid {palette['accent']};
    }}
    .stExpander {{
        background-color: {palette['sidebar']} !important;
        color: {palette['text']} !important;
        border: 1px solid {palette['primary']} !important;
    }}
    .stButton>button {{
        background-color: {palette['primary']};
        color: white;
        border-radius: 5px;
        font-weight: bold;
        border: none;
        padding: 0.5em 1em;
    }}
    .stButton>button:hover {{
        background-color: {palette['accent']};
        color: white;
    }}
    .stTextInput>div>div>input {{
        background-color: {palette['sidebar']};
        color: {palette['text']};
        border-radius: 5px;
        border: 1px solid {palette['accent']};
    }}
    h1, h2, h3, h4 {{
        color: {palette['accent']};
    }}
    .stMarkdown {{
        color: {palette['text']};
    }}
    .stAlert-success {{
        background-color: {palette['positive']}30;
        color: {palette['text']};
        border-left: 5px solid {palette['positive']};
    }}
</style>
""", unsafe_allow_html=True)

def format_sentiment(label, score):
    if label == "POSITIVE":
        emoji = "😊"
        message = "Positive mood"
        explanation = "Your entry expresses optimism or positivity."
        color = sentiment_colors["Positive"]
    elif label == "NEGATIVE":
        emoji = "😞"
        message = "Negative mood"
        explanation = "Your entry expresses worry or negativity."
        color = sentiment_colors["Negative"]
    else:
        emoji = "😐"
        message = "Neutral mood"
        explanation = "Your entry is factual or balanced."
        color = sentiment_colors["Neutral"]
    return f"<span style='color:{color}; font-size:1.2em'>{emoji} <b>{message}</b> ({score:.2f})</span><br><span style='font-size:1em'>{explanation}</span>"

# --- Sidebar ---
st.sidebar.header("Journal Controls")
filter_date = st.sidebar.date_input("Filter by date", value=None)
search_keyword = st.sidebar.text_input("Search keyword")
st.sidebar.markdown("---")
st.sidebar.write("Powered by Streamlit, Hugging Face Transformers, and spaCy.")

# --- Session state setup ---
if "journal" not in st.session_state:
    st.session_state.journal = Journal()
if "ai_analyzer" not in st.session_state:
    st.session_state.ai_analyzer = AIAnalyzer()
if "edit_entry_index" not in st.session_state:
    st.session_state.edit_entry_index = None
if "edit_entry_text" not in st.session_state:
    st.session_state.edit_entry_text = ""

# --- Tabs Layout ---
tab1, tab2, tab3 = st.tabs(["New Entry", "Journal Entries", "Analytics"])

# --- New Entry ---
with tab1:
    st.markdown(f"<h2 style='color:{palette['accent']};'>Write your journal entry</h2>", unsafe_allow_html=True)
    entry_text = st.text_area("What's on your mind today?", height=150)
    if st.button("Submit Entry"):
        if entry_text.strip():
            summary = st.session_state.ai_analyzer.summarize(entry_text)
            keywords = st.session_state.ai_analyzer.extract_keywords(entry_text)
            sentiment_label, sentiment_score = st.session_state.ai_analyzer.analyze_sentiment(entry_text)
            entry = JournalEntry(entry_text, summary, keywords, sentiment_label, sentiment_score)
            st.session_state.journal.add_entry(entry)
            st.success("Entry added!")

# --- Journal Entries ---
with tab2:
    st.markdown(f"<h2 style='color:{palette['accent']};'>Your Journal Entries</h2>", unsafe_allow_html=True)
    entries = st.session_state.journal.get_entries()
    # Filter by date and keyword
    if filter_date:
        entries = [e for e in entries if e.created_at.date() == filter_date]
    if search_keyword:
        entries = [e for e in entries if search_keyword.lower() in e.text.lower()]

    if entries:
        for i, entry in enumerate(reversed(entries)):
            entry_index = len(entries) - i - 1  # index in original entries list
            with st.expander(f"Entry #{len(entries)-i} ({entry.created_at.strftime('%Y-%m-%d %H:%M')})"):
                # Check if editing this entry
                if st.session_state.edit_entry_index == entry_index:
                    # Show text area for editing
                    new_text = st.text_area(
                        "Edit your entry:",
                        value=st.session_state.edit_entry_text or entry.text,
                        key=f"edit_area_{entry_index}"
                    )
                    st.session_state.edit_entry_text = new_text
                    if st.button("Save", key=f"save_{entry_index}"):
                        if new_text.strip():
                            summary = st.session_state.ai_analyzer.summarize(new_text)
                            keywords = st.session_state.ai_analyzer.extract_keywords(new_text)
                            sentiment_label, sentiment_score = st.session_state.ai_analyzer.analyze_sentiment(new_text)
                            entry.text = new_text
                            entry.summary = summary
                            entry.keywords = keywords
                            entry.sentiment_label = sentiment_label
                            entry.sentiment_score = sentiment_score
                            st.session_state.journal.save_entries()
                            st.session_state.edit_entry_index = None
                            st.session_state.edit_entry_text = ""
                            st.success("Entry updated!")
                            st.rerun()
                    if st.button("Cancel", key=f"cancel_{entry_index}"):
                        st.session_state.edit_entry_index = None
                        st.session_state.edit_entry_text = ""
                        st.rerun()
                else:
                    st.write("**Original:**", entry.text)
                    st.write("**Summary:**", entry.summary)
                    st.write("**Topics/Keywords:**", ", ".join(entry.keywords))
                    st.markdown(format_sentiment(entry.sentiment_label, entry.sentiment_score), unsafe_allow_html=True)
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("Edit", key=f"edit_{entry_index}"):
                            st.session_state.edit_entry_index = entry_index
                            st.session_state.edit_entry_text = entry.text
                            st.rerun()
                    with col2:
                        if st.button("Delete", key=f"del_{entry_index}"):
                            st.session_state.journal.entries.pop(entry_index)
                            st.session_state.journal.save_entries()
                            st.success("Entry deleted!")
                            st.rerun()
    else:
        st.write("No entries yet. Start journaling!")

# --- Analytics ---
with tab3:
    st.markdown(f"<h2 style='color:{palette['accent']};'>Sentiment Trend Over Time</h2>", unsafe_allow_html=True)
    entries = st.session_state.journal.get_entries()
    if entries:
        df = pd.DataFrame([
            {
                "Date": e.created_at,
                "Sentiment Value": 1 if e.sentiment_label == "POSITIVE" else -1 if e.sentiment_label == "NEGATIVE" else 0,
                "Sentiment Label": "Positive" if e.sentiment_label == "POSITIVE"
                                  else "Negative" if e.sentiment_label == "NEGATIVE"
                                  else "Neutral",
                "Emoji": "😊" if e.sentiment_label == "POSITIVE"
                       else "😞" if e.sentiment_label == "NEGATIVE"
                       else "😐"
            }
            for e in entries
        ])
        chart = alt.Chart(df).mark_line(point=True).encode(
            x=alt.X('Date:T', title='Date'),
            y=alt.Y('Sentiment Value:Q',
                    title='Mood',
                    scale=alt.Scale(domain=[-1, 1]),
                    axis=alt.Axis(
                        labelExpr="datum.value == 1 ? 'Positive' : datum.value == -1 ? 'Negative' : 'Neutral'",
                        values=[-1, 0, 1]
                    )),
            color=alt.Color('Sentiment Label:N', scale=alt.Scale(domain=list(sentiment_colors.keys()), range=list(sentiment_colors.values())),
                            legend=alt.Legend(title="Mood")),
            tooltip=[
                alt.Tooltip('Date:T', title="Date"),
                alt.Tooltip('Sentiment Label:N', title="Mood"),
                alt.Tooltip('Emoji:N', title="Emoji")
            ]
        ).properties(
            width=700,
            height=350,
            title="Your Mood History"
        )
        st.altair_chart(chart, use_container_width=True)
        st.markdown(f"""
        <span style='font-size:1.2em'>
        <b>Legend:</b>
        <span style='color:{sentiment_colors['Positive']}'>😊 Positive</span>,
        <span style='color:{sentiment_colors['Negative']}'>😞 Negative</span>,
        <span style='color:{sentiment_colors['Neutral']}'>😐 Neutral</span>
        </span>
        """, unsafe_allow_html=True)
        with st.expander("What do these moods mean?"):
            st.markdown(f"""
            <span style='color:{sentiment_colors['Positive']}'>😊 Positive mood</span>: Optimistic, happy, or upbeat entries.<br>
            <span style='color:{sentiment_colors['Negative']}'>😞 Negative mood</span>: Sad, worried, or downbeat entries.<br>
            <span style='color:{sentiment_colors['Neutral']}'>😐 Neutral mood</span>: Reflective, balanced, or factual entries.
            """, unsafe_allow_html=True)
    else:
        st.write("No entries yet. Start journaling!")