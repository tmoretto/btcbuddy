import axios from 'axios';
import { Signal, PriceData, Candle } from '../types/signal';
import { API_URL } from '../utils/constants';

const api = axios.create({
  baseURL: `${API_URL}/api/v1`,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const signalService = {
  async getSignal(timeframe: string): Promise<Signal> {
    const response = await api.get<Signal>(`/signals/${timeframe}`);
    return response.data;
  },

  async getAllSignals(
    timeframes: string[] = ['1h', '4h', '1d']
  ): Promise<{ signals: Record<string, Signal>; errors: Record<string, string> | null }> {
    const response = await api.get('/signals/', {
      params: { timeframes: timeframes.join(',') },
    });
    return response.data;
  },
};

export const priceService = {
  async getCurrentPrice(): Promise<PriceData> {
    const response = await api.get<PriceData>('/prices/current');
    return response.data;
  },

  async getPriceData(
    timeframe: string,
    limit: number = 100
  ): Promise<{ timeframe: string; count: number; candles: Candle[] }> {
    const response = await api.get(`/prices/${timeframe}`, {
      params: { limit },
    });
    return response.data;
  },
};

export const userService = {
  async registerDevice(pushToken: string, platform: string): Promise<void> {
    // TODO: Implement when backend has user endpoints
    console.log('Registering device:', { pushToken, platform });
  },
};

export default api;
