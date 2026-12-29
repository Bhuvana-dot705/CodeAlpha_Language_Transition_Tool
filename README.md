# CodeAlpha Language Translation Tool

A Streamlit application that translates text between 12 languages using `googletrans`. Users can choose a source language or use automatic detection, then view the translated text and language details.

## About Me

I am pursuing a B.Tech in Computer Science and Engineering (Artificial Intelligence and Machine Learning) at SRM Institute of Science and Technology (SRMIST), Kattankulathur (KTR), Chennai. I am interested in exploring how AI and software can solve practical problems. I enjoy learning new concepts and tools, experimenting with ideas, and building hands-on projects that help me grow as a developer.

GitHub: [@Bhuvana-dot705](https://github.com/Bhuvana-dot705)

## Repository Structure

```text
.
├── Project_1_Language_Translation_Tool.py
├── README.md
└── requirements.txt
```

## Projects at a Glance

| Task | Project | Repository |
|---|---|---|
| Task 1 | Language Translation Tool | This repository |
| Task 2 | FAQ Chatbot | [CodeAlpha_FAQ_ChatBot](https://github.com/Bhuvana-dot705/CodeAlpha_FAQ_ChatBot) |
| Task 4 | Object Detection and Tracking | [CodeAlpha_Object_Detection_and_Tracking](https://github.com/Bhuvana-dot705/CodeAlpha_Object_Detection_and_Tracking) |

## Task 1: Language Translation Tool

### Objective

Build an interactive application that translates user-provided text between a selection of languages and supports automatic source-language detection.

### What I Did

- Built a Streamlit interface for entering text and selecting source and target languages.
- Integrated the `googletrans` translation library.
- Added automatic source-language detection as well as manual source selection.
- Displayed the translated text and source/target language information.
- Added validation for empty input and an error message for translation failures.

### Key Results

| Area | Result |
|---|---|
| Language options | 12: English, Spanish, French, German, Chinese, Japanese, Korean, Russian, Arabic, Hindi, Portuguese, and Italian |
| Source language | Can be selected manually or set to automatic detection |
| Translation output | Displays the translated text and language information |
| Error handling | Warns when input is empty and reports translation errors |
| Additional controls | Copy and text-to-speech buttons are present; clipboard writing and speech synthesis are not implemented |

### Tech Stack

- Python
- Streamlit
- `googletrans`

## Run Locally

Use Python 3 and run these commands from the repository directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run Project_1_Language_Translation_Tool.py
```

## Notes

- Translation requires a working connection to the translation service used by `googletrans`.
- The confidence value is displayed only when the translation response provides one.
- The copy control displays the translated text in the app; it does not currently write directly to the system clipboard.
- Text-to-speech is a placeholder interface control.
