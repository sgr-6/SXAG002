# AuraX Legal Document Agent (Streamlit edition)

A Streamlit app that reads a legal document (a rental agreement, an employment contract, terms of service) and explains it in plain language. Upload a PDF and the app uses Google Gemini to summarise it, flag risky clauses, list your obligations and suggest next steps. You can ask follow-up questions and draft a pushback email, in English or one of four Indian languages.

Built by Team AuraX for LUMINUS 2026 at RNSIT. A full React + Express version of the same idea is in [sgr-6/AuraX](https://github.com/sgr-6/AuraX).

> AI-generated analysis is for understanding a document, not legal advice.

## Features

- **PDF upload:** text is extracted with `pypdf` (the first 25,000 characters are sent for analysis).
- **Structured analysis** from Gemini (`gemini-2.0-flash`), shown as a traffic-light report:
  - plain-English summary
  - 🔴 red flags: dangerous or one-sided clauses
  - 🟡 obligations: what you must do
  - 🟢 safe terms: standard or protective clauses
  - recommended next steps
- **Document Q&A:** a chat box that answers questions using the document and the conversation so far.
- **Pushback email:** turns the red flags into a polite negotiation email, with an **Open in Gmail** button that pre-fills a Gmail draft.
- **Languages:** English, Kannada, Hindi, Tamil and Telugu. Results and answers are translated with `deep-translator` (Google Translate), and questions asked in another language are translated to English first.
- **Bring your own key:** the Gemini API key is entered in the sidebar for each session and is not stored.

## Run locally

Requires Python 3.9+ and a Google Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

```bash
git clone https://github.com/sgr-6/SXAG002.git
cd SXAG002
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Streamlit opens the app at http://localhost:8501. Paste your Gemini API key in the sidebar, pick a language and upload a PDF.

Translation and the Gemini calls both need an internet connection.

## Tech stack

| Part | Library |
| --- | --- |
| UI | Streamlit (custom CSS theme) |
| LLM | `google-generativeai` (Gemini 2.0 Flash) |
| PDF parsing | `pypdf` |
| Translation | `deep-translator` |

## Files

```
app.py            # the whole Streamlit app: UI, prompts, Gemini calls, translation
requirements.txt  # Python dependencies
```
