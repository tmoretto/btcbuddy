import React from 'react';
import { View, Text, StyleSheet, TouchableOpacity } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
import SignalBadge from './SignalBadge';
import ConfidenceMeter from './ConfidenceMeter';
import { Signal } from '../../types/signal';
import { GRADIENTS } from '../../utils/colors';

interface SignalCardProps {
  signal: Signal;
  onPress?: () => void;
}

export default function SignalCard({ signal, onPress }: SignalCardProps) {
  const getGradientColors = (): readonly [string, string] => {
    const gradientMap: Record<string, readonly [string, string]> = {
      strong_buy: GRADIENTS.strongBuy,
      buy: GRADIENTS.buy,
      weak_buy: GRADIENTS.weakBuy,
      hold: GRADIENTS.hold,
      weak_sell: GRADIENTS.weakSell,
      sell: GRADIENTS.sell,
      strong_sell: GRADIENTS.strongSell,
    };
    return gradientMap[signal.signal_type] || GRADIENTS.hold;
  };

  const formatPrice = (price: number) => {
    return price.toLocaleString('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
      maximumFractionDigits: 0,
    });
  };

  return (
    <TouchableOpacity onPress={onPress} activeOpacity={0.9}>
      <LinearGradient
        colors={getGradientColors()}
        style={styles.container}
        start={{ x: 0, y: 0 }}
        end={{ x: 1, y: 1 }}
      >
        <View style={styles.header}>
          <SignalBadge type={signal.signal_type} size="large" />
          <Text style={styles.timeframe}>{signal.timeframe} chart</Text>
        </View>

        <Text style={styles.price}>{formatPrice(signal.price)}</Text>

        <ConfidenceMeter confidence={signal.confidence} />

        <View style={styles.summaryContainer}>
          <Text style={styles.summaryTitle}>What This Means</Text>
          <Text style={styles.summaryText}>{signal.summary}</Text>
        </View>

        <View style={styles.recommendationContainer}>
          <Text style={styles.recommendationTitle}>Recommendation</Text>
          <Text style={styles.recommendationText}>{signal.recommendation}</Text>
        </View>

        {onPress && (
          <Text style={styles.learnMore}>Tap to see detailed analysis</Text>
        )}
      </LinearGradient>
    </TouchableOpacity>
  );
}

const styles = StyleSheet.create({
  container: {
    margin: 16,
    borderRadius: 16,
    padding: 20,
  },
  header: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 8,
  },
  timeframe: {
    color: 'rgba(255,255,255,0.8)',
    fontSize: 14,
  },
  price: {
    color: '#fff',
    fontSize: 28,
    fontWeight: '700',
    marginVertical: 8,
  },
  summaryContainer: {
    marginTop: 16,
  },
  summaryTitle: {
    color: '#fff',
    fontSize: 16,
    fontWeight: '600',
    marginBottom: 8,
  },
  summaryText: {
    color: 'rgba(255,255,255,0.9)',
    fontSize: 14,
    lineHeight: 22,
  },
  recommendationContainer: {
    marginTop: 16,
    padding: 12,
    backgroundColor: 'rgba(255,255,255,0.1)',
    borderRadius: 8,
  },
  recommendationTitle: {
    color: '#fff',
    fontSize: 14,
    fontWeight: '600',
    marginBottom: 4,
  },
  recommendationText: {
    color: 'rgba(255,255,255,0.9)',
    fontSize: 14,
    lineHeight: 20,
  },
  learnMore: {
    marginTop: 16,
    textAlign: 'center',
    color: 'rgba(255,255,255,0.6)',
    fontSize: 12,
  },
});
