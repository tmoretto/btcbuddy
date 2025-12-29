import { create } from 'zustand';
import { Signal } from '../types/signal';
import { signalService } from '../services/api';

interface SignalState {
  signals: Record<string, Signal>;
  loading: boolean;
  error: string | null;
  lastUpdated: Date | null;
  fetchSignal: (timeframe: string) => Promise<void>;
  fetchAllSignals: (timeframes?: string[]) => Promise<void>;
  clearError: () => void;
}

export const useSignalStore = create<SignalState>((set, get) => ({
  signals: {},
  loading: false,
  error: null,
  lastUpdated: null,

  fetchSignal: async (timeframe: string) => {
    set({ loading: true, error: null });
    try {
      const signal = await signalService.getSignal(timeframe);
      set((state) => ({
        signals: { ...state.signals, [timeframe]: signal },
        loading: false,
        lastUpdated: new Date(),
      }));
    } catch (error: any) {
      set({
        loading: false,
        error: error.message || 'Failed to fetch signal',
      });
    }
  },

  fetchAllSignals: async (timeframes = ['1h', '4h', '1d']) => {
    set({ loading: true, error: null });
    try {
      const { signals, errors } = await signalService.getAllSignals(timeframes);
      set({
        signals: { ...get().signals, ...signals },
        loading: false,
        lastUpdated: new Date(),
        error: errors ? Object.values(errors).join(', ') : null,
      });
    } catch (error: any) {
      set({
        loading: false,
        error: error.message || 'Failed to fetch signals',
      });
    }
  },

  clearError: () => set({ error: null }),
}));
