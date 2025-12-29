# BTCBuddy

Bitcoin trading analysis app that sends push notifications with buy/sell signals in plain English for users without trading background.

## Features

- Real-time Bitcoin price tracking
- Technical analysis using RSI, MACD, Bollinger Bands, and Moving Averages
- Multiple timeframe support (1m, 5m, 15m, 1h, 4h, 1d, 1w, 1M)
- Plain English explanations of signals
- Push notifications for trading opportunities
- Confidence scoring based on indicator agreement

## Project Structure

```
btcbuddy/
├── backend/          # Python FastAPI backend
│   ├── app/
│   │   ├── api/      # API endpoints
│   │   ├── core/     # Signal generation & indicators
│   │   ├── models/   # Database models
│   │   ├── services/ # Business logic
│   │   └── jobs/     # Background scheduler
│   └── docker-compose.yml
│
└── mobile/           # React Native Expo app
    └── src/
        ├── screens/      # App screens
        ├── components/   # UI components
        ├── store/        # Zustand state
        └── services/     # API client
```

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- Expo CLI (`npm install -g expo-cli`)
- iOS Simulator (Mac) or Android Emulator, or physical device with Expo Go

### Backend Setup

1. Navigate to backend directory:
   ```bash
   cd backend
   ```

2. Start with Docker Compose (includes PostgreSQL):
   ```bash
   docker-compose up -d
   ```

3. The API will be available at `http://localhost:8000`

4. View API docs at `http://localhost:8000/docs`

**Alternative: Run without Docker**

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Start PostgreSQL separately, then:
uvicorn app.main:app --reload
```

### Mobile App Setup

1. Navigate to mobile directory:
   ```bash
   cd mobile
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Update API URL in `src/utils/constants.ts`:
   - For local development: `http://localhost:8000`
   - For physical device: Use your machine's IP address (e.g., `http://192.168.1.100:8000`)

4. Start Expo:
   ```bash
   npx expo start
   ```

5. Scan QR code with Expo Go app, or press:
   - `i` for iOS Simulator
   - `a` for Android Emulator

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/prices/current` | Current BTC price + 24h stats |
| `GET /api/v1/prices/{timeframe}` | OHLCV candle data |
| `GET /api/v1/signals/{timeframe}` | Trading signal for timeframe |
| `GET /api/v1/signals/` | Signals for multiple timeframes |

### Example Response

```json
{
  "signal_type": "buy",
  "confidence": 0.72,
  "price": 43250.00,
  "timeframe": "1h",
  "summary": "Conditions look favorable for buying on the hourly chart.\n\nKey findings:\n- RSI is 32 (below 30). Bitcoin may be getting oversold.\n- MACD is positive - upward momentum is present.",
  "recommendation": "Buy signal for intraday trading. Conditions favor upward movement - consider entering a position if it fits your strategy."
}
```

## Signal Types

| Signal | Meaning |
|--------|---------|
| `strong_buy` | Multiple indicators strongly suggest buying |
| `buy` | Technical indicators lean bullish |
| `weak_buy` | Slight bullish bias |
| `hold` | Mixed signals, no clear direction |
| `weak_sell` | Slight bearish bias |
| `sell` | Technical indicators lean bearish |
| `strong_sell` | Multiple indicators suggest selling/caution |

## Technical Indicators

- **RSI (25%)**: Momentum - overbought above 70, oversold below 30
- **MACD (30%)**: Trend direction and momentum via crossovers
- **Bollinger Bands (20%)**: Volatility and potential reversal zones
- **Moving Averages (25%)**: SMA 20/50/200 trend analysis

## Configuration

### Backend (.env)
```env
DATABASE_URL=postgresql+asyncpg://btcbuddy:btcbuddy@localhost:5432/btcbuddy
BINANCE_BASE_URL=https://api.binance.com
DEBUG=true
```

### Mobile (app.json)
Update `expo.extra.apiUrl` with your backend URL.

## Disclaimer

This app provides trading signals for informational purposes only. Always do your own research before making trading decisions. The developers are not responsible for any financial losses.

## License

MIT
