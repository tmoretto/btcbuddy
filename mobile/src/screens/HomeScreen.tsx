import React, { useEffect, useState } from 'react';
import { View, ScrollView, StyleSheet, RefreshControl, Text } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import PriceDisplay from '../components/charts/PriceDisplay';
import SignalCard from '../components/signals/SignalCard';
import TimeframeSelector from '../components/charts/TimeframeSelector';
import { useSignalStore } from '../store/signalStore';
import { usePriceStore } from '../store/priceStore';
import { COLORS } from '../utils/colors';

export default function HomeScreen() {
  const { signals, fetchSignal, fetchAllSignals, loading: signalLoading } = useSignalStore();
  const {
    currentPrice,
    priceChange,
    priceChangePercent,
    fetchPrice,
    loading: priceLoading,
  } = usePriceStore();

  const [selectedTimeframe, setSelectedTimeframe] = useState('1h');

  useEffect(() => {
    fetchPrice();
    fetchAllSignals(['1h', '4h', '1d']);

    // Refresh price every 30 seconds
    const priceInterval = setInterval(fetchPrice, 30000);
    return () => clearInterval(priceInterval);
  }, []);

  useEffect(() => {
    if (!signals[selectedTimeframe]) {
      fetchSignal(selectedTimeframe);
    }
  }, [selectedTimeframe]);

  const onRefresh = async () => {
    await Promise.all([fetchPrice(), fetchSignal(selectedTimeframe)]);
  };

  const currentSignal = signals[selectedTimeframe];

  return (
    <SafeAreaView style={styles.container} edges={['top']}>
      <ScrollView
        contentContainerStyle={styles.scrollContent}
        refreshControl={
          <RefreshControl
            refreshing={signalLoading || priceLoading}
            onRefresh={onRefresh}
            tintColor={COLORS.primary}
          />
        }
      >
        {/* Header */}
        <Text style={styles.title}>BTCBuddy</Text>

        {/* Price Display */}
        <PriceDisplay
          price={currentPrice}
          change={priceChange}
          changePercent={priceChangePercent}
        />

        {/* Timeframe Selector */}
        <TimeframeSelector
          selected={selectedTimeframe}
          onSelect={setSelectedTimeframe}
        />

        {/* Current Signal */}
        {currentSignal ? (
          <SignalCard signal={currentSignal} />
        ) : (
          <View style={styles.loadingContainer}>
            <Text style={styles.loadingText}>
              {signalLoading ? 'Loading signal...' : 'Pull to refresh'}
            </Text>
          </View>
        )}

        {/* Additional Info */}
        <View style={styles.infoContainer}>
          <Text style={styles.infoText}>
            Signals are based on RSI, MACD, Bollinger Bands, and Moving Averages.
            Always do your own research before trading.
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
  scrollContent: {
    flexGrow: 1,
  },
  title: {
    fontSize: 24,
    fontWeight: '700',
    color: COLORS.primary,
    textAlign: 'center',
    paddingTop: 16,
  },
  loadingContainer: {
    padding: 40,
    alignItems: 'center',
  },
  loadingText: {
    color: COLORS.textSecondary,
    fontSize: 16,
  },
  infoContainer: {
    padding: 20,
    marginTop: 'auto',
  },
  infoText: {
    color: COLORS.textMuted,
    fontSize: 12,
    textAlign: 'center',
    lineHeight: 18,
  },
});
