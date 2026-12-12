# PDFEasy

![Python](https://img.shields.io/badge/Python-3.12-3776ab)
![Flask](https://img.shields.io/badge/Flask-backend-black)
![Languages](https://img.shields.io/badge/Languages-English%20%7C%20Tamil-orange)
![Privacy](https://img.shields.io/badge/Files%20saved-none-green)

A simple, free PDF tools website built with Flask and Python. Works in **English and Tamil**.

**[Try the live site](https://pdf-easy-dazp.onrender.com)**

<img width="1917" height="907" alt="PDFEasy home page" src="https://github.com/user-attachments/assets/13abdc81-1057-46c3-a951-6c051294fc99" />

## The problem

Most online PDF tools ask you to sign up, show many ads, or keep your files on their servers. Many are also only in English.

**PDFEasy does the common jobs with no sign-up, and it never stores your file.** The site is also available in Tamil, so more students and families can use it comfortably.

## Tools

| Tool | What it does |
|---|---|
| Merge PDF | Joins several PDFs into one file |
| Split PDF | Extracts a page range, for example `2-5` |
| Images to PDF | Turns one or more images into a single PDF |
| Rotate PDF | Rotates the pages of a PDF |

## Architecture

```mermaid
flowchart LR
    U([User]) --> B["Browser<br/>HTML + CSS<br/>English / Tamil"]
    B -->|"upload files"| F["Flask app<br/>app.py"]
    F --> R{"Which tool?"}
    R -->|"Merge / Split / Rotate"| P["pypdf"]
    R -->|"Images to PDF"| L["Pillow"]
    P --> M[("In-memory buffer<br/>BytesIO")]
    L --> M
    M -->|"send file back"| B
```

### How a request works (Merge PDF)

```mermaid
sequenceDiagram
    actor User
    participant Web as Browser
    participant App as Flask
    participant Lib as pypdf
    participant Mem as Memory

    User->>Web: Choose PDFs and press Merge
    Web->>App: POST files
    App->>Lib: read each PDF
    Lib-->>App: pages
    App->>Mem: write merged PDF into a buffer
    App-->>Web: send the PDF as a download
    Note over App,Mem: Nothing is written to disk.<br/>Memory is freed after the response.
```

## Privacy by design

Files are read **in memory** and sent straight back. Nothing is saved on the server, so there is no stored copy of your documents to leak or clean up.

## Tech stack

| Part | Choice | Why |
|---|---|---|
| Backend | Flask (Python) | Small and easy to read |
| PDF work | pypdf | Merge, split and rotate pages |
| Images | Pillow | Open images and convert them to PDF |
| Frontend | HTML and CSS | No framework, so the page loads fast |
| Hosting | Render | Free deployment from GitHub |

## Run on your computer

```
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000

(On Mac or Linux, use `source venv/bin/activate` instead of `venv\Scripts\activate`.)

## Limitations (honest notes)

- It is a small project for common jobs, not a full PDF editor.
- The site runs on a free host, so the first visit after a quiet period may load slowly.
- No automated tests yet.

## Roadmap

- [ ] Compress PDF
- [ ] Reorder pages by drag and drop
- [ ] Add and remove a password
- [ ] Show a clear message for broken or protected PDFs
- [ ] Add automated tests for split ranges and merge order
- [ ] Add more languages

## What I learned

- Building a Flask app with file uploads and downloads
- Working with PDFs and images using pypdf and Pillow
- Handling files in memory instead of saving them to disk
- Making a site bilingual (English and Tamil)
- Deploying a Python web app on Render

## Author

**Vishal**
GitHub: [YOUR-USERNAME](https://github.com/YOUR-USERNAME)

## License

MIT. See `LICENSE`.
