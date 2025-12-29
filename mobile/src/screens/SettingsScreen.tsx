import React from 'react';
import { View, Text, StyleSheet, Switch, ScrollView } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import Slider from '@react-native-community/slider';
import { useUserStore } from '../store/userStore';
import { COLORS } from '../utils/colors';
import { TIMEFRAMES } from '../utils/constants';

export default function SettingsScreen() {
  const { preferences, updatePreferences } = useUserStore();

  const toggleTimeframe = (timeframe: string) => {
    const current = preferences.timeframes || [];
    const updated = current.includes(timeframe)
      ? current.filter((t) => t !== timeframe)
      : [...current, timeframe];
    updatePreferences({ timeframes: updated });
  };

  return (
    <SafeAreaView style={styles.container} edges={['top']}>
      <ScrollView>
        <Text style={styles.headerTitle}>Settings</Text>

        <Text style={styles.sectionTitle}>Alert Timeframes</Text>
        <Text style={styles.sectionDescription}>
          Choose which timeframes you want to receive alerts for
        </Text>

        {TIMEFRAMES.map((tf) => (
          <View key={tf.value} style={styles.settingRow}>
            <View style={styles.settingInfo}>
              <Text style={styles.settingLabel}>{tf.label}</Text>
              <Text style={styles.settingHint}>{tf.description}</Text>
            </View>
            <Switch
              value={preferences.timeframes?.includes(tf.value)}
              onValueChange={() => toggleTimeframe(tf.value)}
              trackColor={{ false: COLORS.border, true: COLORS.primary }}
              thumbColor="#fff"
            />
          </View>
        ))}

        <Text style={styles.sectionTitle}>Alert Sensitivity</Text>

        <View style={styles.settingRow}>
          <View style={styles.settingInfo}>
            <Text style={styles.settingLabel}>Strong Signals Only</Text>
            <Text style={styles.settingHint}>
              Only notify for strong buy/sell signals
            </Text>
          </View>
          <Switch
            value={preferences.alertStrongOnly}
            onValueChange={(value) =>
              updatePreferences({ alertStrongOnly: value })
            }
            trackColor={{ false: COLORS.border, true: COLORS.primary }}
            thumbColor="#fff"
          />
        </View>

        <View style={styles.sliderContainer}>
          <View style={styles.sliderHeader}>
            <Text style={styles.settingLabel}>Minimum Confidence</Text>
            <Text style={styles.sliderValue}>
              {preferences.alertConfidenceThreshold}%
            </Text>
          </View>
          <Text style={styles.settingHint}>
            Only alert when signal confidence is above this level
          </Text>
          <Slider
            style={styles.slider}
            minimumValue={30}
            maximumValue={90}
            step={5}
            value={preferences.alertConfidenceThreshold}
            onValueChange={(value) =>
              updatePreferences({ alertConfidenceThreshold: value })
            }
            minimumTrackTintColor={COLORS.primary}
            maximumTrackTintColor={COLORS.border}
            thumbTintColor={COLORS.primary}
          />
        </View>

        <Text style={styles.sectionTitle}>Notifications</Text>

        <View style={styles.settingRow}>
          <View style={styles.settingInfo}>
            <Text style={styles.settingLabel}>Push Notifications</Text>
            <Text style={styles.settingHint}>
              Receive trading alerts on your device
            </Text>
          </View>
          <Switch
            value={preferences.pushEnabled}
            onValueChange={(value) =>
              updatePreferences({ pushEnabled: value })
            }
            trackColor={{ false: COLORS.border, true: COLORS.primary }}
            thumbColor="#fff"
          />
        </View>

        <View style={styles.footer}>
          <Text style={styles.footerText}>
            BTCBuddy v1.0.0
          </Text>
          <Text style={styles.footerText}>
            Trading signals are for informational purposes only.
            Always do your own research.
          </Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  headerTitle: {
    fontSize: 28,
    fontWeight: '700',
    color: COLORS.text,
    paddingHorizontal: 16,
    paddingTop: 16,
    paddingBottom: 8,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: COLORS.text,
    marginHorizontal: 16,
    marginTop: 24,
    marginBottom: 4,
  },
  sectionDescription: {
    fontSize: 14,
    color: COLORS.textSecondary,
    marginHorizontal: 16,
    marginBottom: 16,
  },
  settingRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingHorizontal: 16,
    paddingVertical: 14,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.border,
  },
  settingInfo: {
    flex: 1,
    marginRight: 16,
  },
  settingLabel: {
    fontSize: 16,
    color: COLORS.text,
  },
  settingHint: {
    fontSize: 12,
    color: COLORS.textSecondary,
    marginTop: 2,
  },
  sliderContainer: {
    paddingHorizontal: 16,
    paddingVertical: 14,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.border,
  },
  sliderHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  sliderValue: {
    fontSize: 16,
    color: COLORS.primary,
    fontWeight: '600',
  },
  slider: {
    marginTop: 16,
    height: 40,
  },
  footer: {
    padding: 20,
    marginTop: 32,
    alignItems: 'center',
  },
  footerText: {
    fontSize: 12,
    color: COLORS.textMuted,
    textAlign: 'center',
    marginBottom: 8,
  },
});
