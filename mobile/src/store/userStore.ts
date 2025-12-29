import { create } from 'zustand';
import { UserPreferences, DEFAULT_PREFERENCES } from '../types/user';

interface UserState {
  preferences: UserPreferences;
  expoPushToken: string | null;
  updatePreferences: (updates: Partial<UserPreferences>) => void;
  setExpoPushToken: (token: string) => void;
}

export const useUserStore = create<UserState>((set) => ({
  preferences: DEFAULT_PREFERENCES,
  expoPushToken: null,

  updatePreferences: (updates: Partial<UserPreferences>) => {
    set((state) => ({
      preferences: { ...state.preferences, ...updates },
    }));
    // TODO: Sync with backend
  },

  setExpoPushToken: (token: string) => {
    set({ expoPushToken: token });
  },
}));
