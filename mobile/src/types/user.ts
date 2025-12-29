export interface UserPreferences {
  timeframes: string[];
  alertStrongOnly: boolean;
  alertConfidenceThreshold: number;
  pushEnabled: boolean;
  quietHoursStart: number | null;
  quietHoursEnd: number | null;
}

export const DEFAULT_PREFERENCES: UserPreferences = {
  timeframes: ['1h', '4h', '1d'],
  alertStrongOnly: false,
  alertConfidenceThreshold: 60,
  pushEnabled: true,
  quietHoursStart: null,
  quietHoursEnd: null,
};
