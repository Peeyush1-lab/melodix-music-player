# Melodix 🎵

A Python-based desktop music player and playlist manager built as an evolving software engineering project.

Melodix is being developed incrementally to explore practical applications of Python, Data Structures, Algorithms, Object-Oriented Programming, GUI development, persistence, databases, testing, and software architecture.

---

## 📌 Current Status

**Development Version:** `v0.1.0`

Melodix currently provides basic local audio playback using Pygame.

The project is still in its early development stage. Features will be introduced incrementally as the application evolves.

---

## ✨ Current Features

- Load local MP3 files
- Play audio
- Detect when playback ends
- Display basic playback status
- Basic error investigation and environment configuration

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13.15 | Core programming language |
| Pygame 2.6.1 | Audio playback |
| Git | Version control |
| GitHub | Source code and release management |

---

## 📂 Current Project Structure

```text
Melodix/
│
├── music/
│   └── demo_song.mp3
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

> The project structure will evolve as new features and architectural components are introduced.

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Peeyush1-lab/melodix-music-player.git
cd melodix-music-player
```

### 2. Create a virtual environment

Melodix is currently developed using Python 3.13.

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

#### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Add a music file

Place a local MP3 file inside:

```text
music/
```

For example:

```text
music/
└── demo_song.mp3
```

Update the path in `main.py` if the filename is different.

### 6. Run Melodix

```bash
python main.py
```

---

## 🧠 Project Goals

Melodix is being developed as a practical learning and engineering project.

The project will progressively explore:

- Data Structures
- Algorithms
- Object-Oriented Programming
- File Handling
- GUI Development
- Database Management
- Software Architecture
- Testing
- Debugging
- Version Control
- Documentation

The objective is not simply to create a music player, but to understand how a software system evolves from a simple prototype into a structured application.

---

## 🧩 Data Structures & Algorithms

As the project develops, different data structures will be introduced based on the problems they naturally solve.

| Concept | Planned Usage |
|---|---|
| List | Playlist and music library |
| Queue | Upcoming songs |
| Stack | Playback history |
| Dictionary / Hash Table | Fast song lookup |
| Linked List | Previous/next playlist navigation |
| Searching | Finding songs |
| Sorting | Ordering songs |
| Randomization | Shuffle functionality |

The implementation and reasoning behind each data structure will be documented as the corresponding feature is developed.

---

## 🐛 Development & Debugging Journey

Melodix is being developed as a genuine engineering journey.

Problems are not intentionally introduced for the sake of documentation. When a real issue occurs, the investigation, solution, and lessons learned are documented.

### Issue #1 — Python 3.14 and Pygame Compatibility

#### Problem

The initial development environment used Python 3.14.4.

Installing Pygame resulted in a source-build failure:

```text
ModuleNotFoundError:
No module named 'distutils.msvccompiler'
```

Pip attempted to build:

```text
pygame-2.6.1.tar.gz
```

instead of installing a compatible pre-built package.

#### Investigation

The available Python installations were checked and the project environment was recreated using Python 3.13.

Pygame 2.6.1 installed successfully in the new environment.

#### Resolution

Melodix currently uses:

```text
Python 3.13.15
Pygame 2.6.1
```

Basic audio playback was then successfully tested.

#### Lesson Learned

The newest Python version is not necessarily the best runtime for every dependency.

Project environments should be tested against their required packages, and dependencies should be isolated using virtual environments.

---

## 📋 Development Roadmap

### v0.1.x — Basic Audio Player

- [x] Project initialization
- [x] Python virtual environment
- [x] Pygame integration
- [x] Basic MP3 playback
- [x] Playback completion detection
- [x] Initial GitHub repository

### v0.2.0 — Playlist Management

- [ ] Multiple songs
- [ ] Add songs
- [ ] Remove songs
- [ ] Select songs
- [ ] Next song
- [ ] Previous song

### v0.3.0 — DSA Playback Engine

- [ ] Playback queue
- [ ] Queue operations
- [ ] Playback history
- [ ] Stack implementation
- [ ] Shuffle
- [ ] Repeat

### v0.4.0 — Search & Sorting

- [ ] Song search
- [ ] Artist search
- [ ] Sorting by title
- [ ] Sorting by artist
- [ ] Sorting by duration

### v0.5.0 — OOP Architecture

- [ ] Song model
- [ ] Player class
- [ ] Playlist class
- [ ] Music library
- [ ] Queue management
- [ ] Playback history

### v0.6.0 — GUI

- [ ] Desktop interface
- [ ] Play / Pause / Stop
- [ ] Next / Previous
- [ ] Progress bar
- [ ] Volume control
- [ ] Playlist interface
- [ ] Search interface

### v0.7.0 — Persistence

- [ ] Save playlists
- [ ] Load playlists
- [ ] User preferences
- [ ] JSON-based persistence

### v0.8.0 — Database

- [ ] SQLite integration
- [ ] Music library database
- [ ] Playlist database
- [ ] Playback history
- [ ] Favorites

### v0.9.0 — Testing & Stabilization

- [ ] Unit tests
- [ ] Integration tests
- [ ] Edge-case testing
- [ ] Error handling
- [ ] Performance improvements

### v1.0.0 — Complete Music Player

- [ ] Complete feature set
- [ ] Stable GUI
- [ ] Persistent music library
- [ ] Database integration
- [ ] Test coverage
- [ ] Complete documentation
- [ ] Production release

---

## 📚 Documentation

Detailed project documentation will be added as the project evolves.

Planned documentation includes:

```text
docs/
├── architecture.md
├── data-structures.md
├── development-log.md
├── database.md
└── testing.md
```

---

## 🔖 Versioning

Melodix follows Semantic Versioning:

```text
MAJOR.MINOR.PATCH
```

Example:

```text
v0.1.0
```

Version numbers will be updated as the project reaches meaningful milestones.

---

## 🎯 Development Philosophy

Melodix follows an incremental development approach:

```text
Learn
  ↓
Design
  ↓
Implement
  ↓
Test
  ↓
Encounter real problems
  ↓
Debug
  ↓
Fix
  ↓
Document
  ↓
Commit
  ↓
Release
```

The development history is intended to show not only the final product, but also the engineering decisions and learning process behind it.

---

## 📄 License

License information will be added before the first stable release.
