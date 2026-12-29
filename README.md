# CodeAlpha_Language_Transition_Tool
# CodeAlpha AI Internship Projects

A collection of selected projects built for the CodeAlpha AI Internship. The projects explore language translation, FAQ question matching, and video object detection and tracking using Python and Streamlit.

## About Me

I’m pursuing a B.Tech in Computer Science and Engineering (AI & ML) at SRM Institute of Science and Technology (SRMIST), Kattankulathur (KTR), Chennai. I’m curious about how technology can solve real-world problems and enjoy exploring new ideas, learning new tools, and turning what I learn into hands-on projects. I’m especially interested in artificial intelligence, machine learning, and software development, and I’m always looking for opportunities to grow my skills.

GitHub: [@Bhuvana-dot705](https://github.com/Bhuvana-dot705)

## Repository Structure

```text
CODEALPHA/
├── CodeAlpha_Language_Transition_Tool/  # Task 1 project folder
├── CodeAlpha_Chatbot/                   # Task 2 project folder
├── CodeAlpha_ObjectDetection/            # Task 4 project folder
├── Project_1_Language_Translation_Tool.py
├── Project_2_Chatbot_for_FAQs.py
├── Project_4_Object_Detection_and_Tracking.py
├── requirements.txt
├── extract_pdf.py
└── temp_pdf_extraction/
```

The three Python scripts are the main application files. The project folders contain their associated README files.

## Projects at a Glance

| Task | Project | What it does | Main technologies |
|---|---|---|---|
| Task 1 | Language Translation Tool | Translates text between supported languages, with automatic or manual source-language selection | Streamlit, Google Translate |
| Task 2 | FAQ Chatbot | Matches a user’s question to one of 10 predefined FAQs and displays the closest answer | Streamlit, scikit-learn, TF-IDF |
| Task 4 | Object Detection and Tracking | Processes an uploaded video and displays detected and tracked objects | Streamlit, OpenCV, YOLOv8 |

---

## Task 1 — Language Translation Tool

### Objective

Build an interactive application that translates user-provided text between a selection of languages and supports automatic source-language detection.

### What I Did

- Created a Streamlit interface for entering text and choosing source and target languages.
- Connected the application to the `googletrans` translation library.
- Added an automatic source-language option alongside manual source selection.
- Displayed the translated text and source/target language information.
- Added empty-input warnings and translation-error messages.

### Key Results

| Area | Result |
|---|---|
| Language options | 12 languages: English, Spanish, French, German, Chinese, Japanese, Korean, Russian, Arabic, Hindi, Portuguese, and Italian |
| Source language | Can be selected manually or set to automatic detection |
| Translation output | Shows the translated text and language information |
| Error handling | Warns when the input is empty and reports translation errors |
| Additional controls | Copy and text-to-speech buttons are present; clipboard copying and speech synthesis are not implemented yet |

### Tech Stack

- Python
- Streamlit
- `googletrans`

---

## Task 2 — FAQ Chatbot

### Objective

Create a conversational FAQ application that finds a relevant answer from a predefined set of questions using text similarity.

### What I Did

- Prepared a knowledge base of 10 sample CodeAlpha-related FAQ pairs.
- Normalized question text by lowercasing it, removing punctuation, and trimming extra whitespace.
- Used TF-IDF vectorization and cosine similarity to find the stored question closest to the user’s input.
- Built a Streamlit chat interface that retains conversation messages during the session.
- Displayed a similarity score and a rephrasing hint when the score is low.

### Key Results

| Area | Result |
|---|---|
| FAQ knowledge base | 10 predefined question-and-answer pairs |
| Matching method | TF-IDF vectors compared with cosine similarity |
| Chat experience | User and chatbot messages appear in a Streamlit chat interface |
| Low-match feedback | Shows a hint when the similarity score is 0.5 or lower; it still returns the closest stored answer |
| Content | FAQ answers are sample, hard-coded content and should be verified before being used as official information |

### Tech Stack

- Python
- Streamlit
- scikit-learn (`TfidfVectorizer` and cosine similarity)
- NumPy

---

## Task 4 — Object Detection and Tracking

### Objective

Build a video-processing application that detects and tracks objects in uploaded video clips and displays the annotated result.

### What I Did

- Added a Streamlit uploader for MP4, AVI, and MOV video files.
- Used the Ultralytics YOLOv8n model to detect and track objects frame by frame.
- Drew detection annotations, including boxes and labels, on processed frames.
- Added a progress indicator while processing the video.
- Saved and displayed the processed video as `processed_video.mp4`.

### Key Results

| Area | Result |
|---|---|
| Accepted video formats | MP4, AVI, and MOV |
| Detection and tracking | Runs YOLO tracking on each video frame |
| Visual output | Displays annotated frames with detected objects and labels |
| Processing feedback | Shows a progress bar during processing |
| Final output | Plays the processed video in the Streamlit app |

### Tech Stack

- Python
- Streamlit
- OpenCV
- Ultralytics YOLOv8
- NumPy

---

## Overall Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| User interface | Streamlit |
| Translation | `googletrans` |
| Text similarity | scikit-learn TF-IDF and cosine similarity |
| Computer vision | OpenCV and Ultralytics YOLOv8 |
| Numerical operations | NumPy |

## Notes

- Task 2 uses a fixed sample FAQ list; its answers are not generated dynamically.
- The translation app’s copy and text-to-speech controls are interface placeholders, not complete clipboard or speech features.
- The shared `requirements.txt` contains dependencies for multiple projects.
