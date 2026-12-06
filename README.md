# 📈 Crypto Market Data Aggregator

A lightweight, automated Python CLI data pipeline that fetches real-time cryptocurrency market prices via external REST APIs, logs execution events, and persists timestamped market snapshots into structured JSON files.

---

## ✨ Key Features

- **Real-Time Market Fetching:** Retrieves live USD prices and 24-hour percentage changes for major cryptocurrencies (`BTC`, `ETH`, `SOL`).
- **Structured Logging:** Records API request statuses, execution flow, and runtime errors into `log/app.log` using Python's built-in `logging` module.
- **Persistent JSON Storage:** Appends clean, formatted market snapshots to `data/market_data.json` for historical tracking and downstream analysis.
- **Resilient Error Handling:** Gracefully handles network timeouts, HTTP errors, and malformed API payloads.

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **HTTP Client:** `requests` / `httpx`
- **Data Storage:** JSON (`json` module)
- **Monitoring:** Python `logging` module

---

## 📂 Project Structure

```text
crypto-market-aggregator/
├── data/
│   └── market_data.json      # Persisted cryptocurrency price snapshots
├── log/
│   └── app.log               # Application execution & error logs
├── main.py                   # Core API fetching, logging, and storage script
├── requirements.txt          # Python dependencies
├── .gitignore                # Ignored environment and cache files
└── README.md                 # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com
cd crypto-market-aggregator
```

### 2. Create & Activate Virtual Environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Pipeline
```bash
python main.py
```

---

## 📊 Sample Output (`data/market_data.json`)

```json
[
  [
    {
      "symbol": "BTC",
      "price_usd": 45094,
      "change_24h": 2.982448641209206
    },
    {
      "symbol": "ETH",
      "price_usd": 1406.62,
      "change_24h": 0.506399974137082
    },
    {
      "symbol": "SOL",
      "price_usd": 60.13,
      "change_24h": 5.821609388321504
    }
  ]
]
```

---

## 🔮 Future Improvements

- Add automated scheduling (Cron / Task Scheduler) for periodic background ingestion
- Migrate data storage from JSON to **PostgreSQL** with historical trend queries
- Expose aggregated metrics via a **FastAPI** REST endpoint

---

## 👨‍💻 Author

**Ahmed Ali Malik**  
Python Backend & AI Software Engineer  
- **Portfolio:** [ahmedalimalik.dev](https://ahmedalimalik.dev)
- **LinkedIn:** [https://linkedin.com](www.linkedin.com/in/ahmedalimalik-dev)
- **GitHub:** [https://github.com](https://github.com/ahmed0-17)
