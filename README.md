# VectorAlpha crypto optimizer

Mobile-friendly React dashboard and modular Python backtester for Williams %R + DMI/ADX parameter search.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
npm install
```

Run the API and UI in separate terminals:

```powershell
uvicorn main:app --reload
npm run dev
```

Open `http://localhost:5173`. The dashboard starts with five assets and deterministic demo candles. Select Coinbase or Binance for public live historical data. A standalone example is also available:

```powershell
python main.py --cli
```

This writes `outputs/best_settings.csv`. Parameter ranges and risk settings (stop loss, take profit, trailing stop, sizing, and max trades) live in `config.py`. Add data providers by implementing `DataSource.fetch()` in `data_fetcher.py`.

Backtests are research simulations and not financial advice.
