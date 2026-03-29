# 📂 Auto File Organizer

A Python application that automatically watches a directory (like your Downloads folder) and organizes files into folders based on their file extensions.

---

## 🚀 Features

* 👀 Monitors a directory in real-time
* 📁 Automatically sorts files by extension (PDFs, Images, Videos, etc.)
* 🆕 Creates folders dynamically if they don’t exist
* 🔄 Runs continuously in the background
* 🧠 Falls back to an "Others" folder for unknown file types

---

## 🛠️ Tech Stack

* Python 3
* `watchdog` (for filesystem monitoring)
* Standard libraries: `os`, `shutil`, `time`

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/auto-file-organizer.git
cd auto-file-organizer
```

### 2. Install dependencies

```bash
pip install watchdog
```

---

## ▶️ Usage

Run the script:

```bash
python sorter.py
```

By default, it watches your **Downloads** folder.

---

## ⚙️ Configuration

Inside `sorter.py`, you can modify:

### 📍 Directory to watch

```python
WATCH_DIR = os.path.expanduser("~/Downloads")
```

---

### 🗂️ File type mappings

```python
EXTENSION_MAP = {
    "pdf": "PDFs",
    "mp4": "Videos",
    "jpg": "Images",
    "png": "Images",
    "mp3": "Audio",
    "zip": "Archives",
}
```

Unrecognized file types are moved to:

```
Others/
```

---

## 🔄 Run in Background

### Windows (no terminal window)

```bash
pythonw sorter.py
```

---

### Windows (startup on boot)

1. Press `Win + R`
2. Type:

```
shell:startup
```

3. Add a `.bat` file:

```bat
pythonw C:\path\to\sorter.py
```

---

### macOS / Linux

```bash
nohup python3 sorter.py &
```

---

## ⚠️ Known Limitations

* Files still downloading may cause errors
* Duplicate filenames are not handled by default
* Only detects **newly created files**, not existing ones

---

## 🔧 Future Improvements

* Handle duplicate file names automatically
* Smarter file type detection using MIME types
* GUI / system tray application
* Config file (JSON/YAML) for custom rules
* Logging system instead of print statements
* Initial scan of existing files

---

## 🧪 Example

**Before:**

```
Downloads/
    file1.pdf
    video.mp4
    image.png
```

**After:**

```
Downloads/
    PDFs/file1.pdf
    Videos/video.mp4
    Images/image.png
```

---

## 📄 License

MIT License

---

## 🤝 Contributing

Pull requests are welcome. For major changes, open an issue first to discuss what you’d like to change.

---

## 💡 Idea

This project can evolve into a full desktop automation tool or a rule-based file management system.
