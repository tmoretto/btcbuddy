import { create } from 'zustand';
import { PriceData } from '../types/signal';
import { priceService } from '../services/api';

interface PriceState {
  currentPrice: number | null;
  priceChange: number | null;
  priceChangePercent: number | null;
  high24h: number | null;
  low24h: number | null;
  loading: boolean;
  error: string | null;
  lastUpdated: Date | null;
  fetchPrice: () => Promise<void>;
}

export const usePriceStore = create<PriceState>((set) => ({
  currentPrice: null,
  priceChange: null,
  priceChangePercent: null,
  high24h: null,
  low24h: null,
  loading: false,
  error: null,
  lastUpdated: null,

  fetchPrice: async () => {
    set({ loading: true, error: null });
    try {
      const data = await priceService.getCurrentPrice();
      set({
        currentPrice: data.price,
        priceChange: data.price_change_24h,
        priceChangePercent: data.price_change_percent_24h,
        high24h: data.high_24h,
        low24h: data.low_24h,
        loading: false,
        lastUpdated: new Date(),
      });
    } catch (error: any) {
      set({
        loading: false,
        error: error.message || 'Failed to fetch price',
      });
    }
  },
}));
