export type SignalType =
  | 'strong_buy'
  | 'buy'
  | 'weak_buy'
  | 'hold'
  | 'weak_sell'
  | 'sell'
  | 'strong_sell';

export interface Indicator {
  name: string;
  value: number;
  signal: 'bullish' | 'bearish' | 'neutral';
  strength: number;
  explanation: string;
}

export interface Signal {
  signal_type: SignalType;
  confidence: number;
  price: number;
  timeframe: string;
  indicators: {
    rsi: Indicator;
    macd: Indicator;
    bollinger: Indicator;
    moving_averages: Indicator;
  };
  summary: string;
  recommendation: string;
  timestamp: string;
}

export interface PriceData {
  symbol: string;
  price: number;
  price_change_24h: number;
  price_change_percent_24h: number;
  high_24h: number;
  low_24h: number;
  volume_24h: number;
  timestamp: string;
}

export interface Candle {
  timestamp: string;
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
}
