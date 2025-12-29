export const TIMEFRAMES = [
  { value: '1m', label: '1 Min', description: 'Very short-term scalping' },
  { value: '5m', label: '5 Min', description: 'Short-term trading' },
  { value: '15m', label: '15 Min', description: 'Short-term trading' },
  { value: '1h', label: '1 Hour', description: 'Intraday trading' },
  { value: '4h', label: '4 Hour', description: 'Swing trading' },
  { value: '1d', label: '1 Day', description: 'Daily analysis' },
  { value: '1w', label: '1 Week', description: 'Weekly trends' },
  { value: '1M', label: '1 Month', description: 'Long-term trends' },
] as const;

export const DEFAULT_TIMEFRAMES = ['1h', '4h', '1d'];

export const SIGNAL_LABELS = {
  strong_buy: 'Strong Buy',
  buy: 'Buy',
  weak_buy: 'Weak Buy',
  hold: 'Hold',
  weak_sell: 'Weak Sell',
  sell: 'Sell',
  strong_sell: 'Strong Sell',
} as const;

export const SIGNAL_EMOJIS = {
  strong_buy: '🚀',
  buy: '📈',
  weak_buy: '↗️',
  hold: '⏸️',
  weak_sell: '↘️',
  sell: '📉',
  strong_sell: '⚠️',
} as const;

export const API_URL = 'http://localhost:8000';
