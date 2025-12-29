export const COLORS = {
  // Background
  background: '#1a1a2e',
  backgroundSecondary: '#16213e',
  card: '#0f3460',

  // Primary (Bitcoin Orange)
  primary: '#F7931A',
  primaryLight: '#FFB347',

  // Text
  text: '#ffffff',
  textSecondary: '#a0a0a0',
  textMuted: '#6b6b6b',

  // Signals
  buyGradientStart: '#00b894',
  buyGradientEnd: '#00cec9',
  sellGradientStart: '#e17055',
  sellGradientEnd: '#d63031',
  neutralGradientStart: '#636e72',
  neutralGradientEnd: '#2d3436',

  // Status
  success: '#00b894',
  warning: '#fdcb6e',
  error: '#d63031',

  // UI Elements
  border: '#2d3436',
  inputBackground: '#16213e',

  // Chart
  chartGreen: '#00b894',
  chartRed: '#d63031',
  chartLine: '#F7931A',
};

export const GRADIENTS = {
  strongBuy: ['#00b894', '#00cec9'] as const,
  buy: ['#00b894', '#55a88b'] as const,
  weakBuy: ['#55a88b', '#636e72'] as const,
  hold: ['#636e72', '#2d3436'] as const,
  weakSell: ['#b55a4a', '#636e72'] as const,
  sell: ['#e17055', '#d63031'] as const,
  strongSell: ['#d63031', '#c0392b'] as const,
};
