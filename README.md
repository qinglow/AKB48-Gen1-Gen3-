# AKB48 Original Generations API ✨

A beautifully crafted REST API providing historical data for the legendary original three generations of AKB48. 

This API tracks the "Golden Era" of the group, featuring the pioneering members of **Generations 1, 2, and 3**, their debut teams, and strictly accurate title-track (A-side) senbatsu participation history.

## 🌸 Features

- **The Original 51**: Complete profiles for every member from Gen 1, 2, and 3.
- **Historical Accuracy**: Meticulously mapped senbatsu participation for the first 34 major singles (from *Sakura no Hanabiratachi* to *Koi Suru Fortune Cookie*).
- **Lineage Integrity**: Members are locked to their original debut teams (Team A, K, or B).
- **Japanese Support**: Includes original Japanese Kanji/Kana names for every member.
- **Royal Court**: Built-in ranking system based on total A-side appearances.

## 🛠️ API Endpoints

- `GET /members` - List all original members.
- `GET /members/<id>` - Detailed profile with full senbatsu history.
- `GET /members/rankings` - The "Royal Court" (Ranked by participation count).
- `GET /senbatsu` - List all 34 archived title singles.
- `GET /senbatsu/<id>/members` - Members who participated in a specific title track.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Flask

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/qinglow/AKB48-Gen1-Gen3-.git
   cd AKB48-Gen1-Gen3-
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   python app.py
   ```
   The API will be live at `http://127.0.0.1:5000`

## ☁️ Deployment

This API is designed to be hosted on **Render**, **Heroku**, or **Railway**.

1. Connect this repo to your hosting provider.
2. **Build Command**: `pip install -r requirements.txt`
3. **Start Command**: `gunicorn app:app`

## 📜 Technical Details
- **Backend**: Python / Flask
- **Database**: SQLite3 (Automatically seeded on first run)
- **CORS**: Enabled for all origins (Public Use)

---
*Created for the preservation of AKB48's Golden Era history.* 🌹
