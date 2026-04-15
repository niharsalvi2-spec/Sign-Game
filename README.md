# 🎮 Hand Sign Subway Surfers

A browser-based **Subway Surfers**-style endless runner game controlled by **real hand gestures** using your webcam — powered by **MediaPipe Hands**.

## 🚀 Live Demo
> **[Play it on GitHub Pages →](https://niharsalvi2-spec.github.io/Sign-Game/)**

---

## ✨ Features

- **Camera-Based Gesture Training** — Record your own custom hand signs for each action. No predefined signs!
- **MediaPipe Hands** — Real-time hand landmark detection via webcam (no install)
- **Subway Surfers Aesthetic** — Red arch tunnel walls, sandy tracks, golden coins, yellow/blue trains
- **Euclidean Distance Matching** — Normalized landmark vectors ensure high accuracy
- **localStorage Persistence** — Your gesture templates survive page refresh
- **Keyboard Fallback** — Arrow keys + `P` to pause

---

## 🖐 How Gesture Training Works

1. Click **🖐 TRAIN MY GESTURES** on the title screen
2. For each of 4 actions (**JUMP, SLIDE, LEFT, RIGHT**):
   - Show your hand to the camera (any sign you like)
   - Press **🔴 RECORD** — hold for 2 seconds
   - The system captures ~60 frames and averages them into a landmark template
   - Warns if your sign is too similar to a previously recorded one
3. Press **✅ DONE — PLAY NOW!**

During gameplay, your live hand is compared to all 4 templates using **Euclidean distance on normalized hand landmarks**.

---

## 🎮 Controls

| Action | Gesture (custom) | Keyboard |
|---|---|---|
| Jump | Your recorded sign | ↑ Arrow |
| Slide | Your recorded sign | ↓ Arrow |
| Move Left | Your recorded sign | ← Arrow |
| Move Right | Your recorded sign | → Arrow |
| Pause | — | P / Space |

---

## 🛠 Tech Stack

| Tool | Role |
|---|---|
| HTML5 Canvas | Game engine & rendering |
| MediaPipe Hands (CDN) | Real-time hand landmark detection |
| Vanilla JS | Game logic & gesture matching |
| localStorage | Gesture template persistence |

---

## 📁 Project Structure

```
/
├── index.html                    # Main game (everything in one file)
└── Subway-Surfers-Pose-and-Hand/ # Reference Python implementation
    ├── main.py
    ├── pose.py
    ├── controlkeys.py
    ├── web_app.py
    └── templates/
        └── index.html
```

---

## ⚙️ Running Locally

```bash
# Option 1: VS Code Live Server
# Right-click index.html → Open with Live Server

# Option 2: Python
python -m http.server 5500
# Then open http://localhost:5500
```

> **Note:** MediaPipe camera requires **HTTPS or localhost**. Chrome recommended.

---

## 🎓 Academic Context
Built for IVP (Image and Video Processing) coursework — demonstrating real-time hand gesture recognition in the browser using normalized MediaPipe landmark matching.
