import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { COLORS } from '../../utils/colors';

interface PriceDisplayProps {
  price: number | null;
  change: number | null;
  changePercent?: number | null;
}

export default function PriceDisplay({
  price,
  change,
  changePercent,
}: PriceDisplayProps) {
  const isPositive = (change ?? 0) >= 0;

  const formatPrice = (value: number | null) => {
    if (value === null) return '--';
    return value.toLocaleString('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
      maximumFractionDigits: 0,
    });
  };

  const formatChange = (value: number | null) => {
    if (value === null) return '--';
    const sign = value >= 0 ? '+' : '';
    return `${sign}${value.toLocaleString('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
      maximumFractionDigits: 0,
    })}`;
  };

  const formatPercent = (value: number | null) => {
    if (value === null) return '';
    const sign = value >= 0 ? '+' : '';
    return `(${sign}${value.toFixed(2)}%)`;
  };

  return (
    <View style={styles.container}>
      <Text style={styles.label}>Bitcoin (BTC)</Text>
      <Text style={styles.price}>{formatPrice(price)}</Text>
      <View style={styles.changeRow}>
        <Ionicons
          name={isPositive ? 'trending-up' : 'trending-down'}
          size={20}
          color={isPositive ? COLORS.success : COLORS.error}
        />
        <Text
          style={[
            styles.change,
            { color: isPositive ? COLORS.success : COLORS.error },
          ]}
        >
          {formatChange(change)} {formatPercent(changePercent)} 24h
        </Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    padding: 20,
    alignItems: 'center',
  },
  label: {
    color: COLORS.textSecondary,
    fontSize: 14,
    marginBottom: 4,
  },
  price: {
    color: COLORS.text,
    fontSize: 36,
    fontWeight: '700',
  },
  changeRow: {
    flexDirection: 'row',
    alignItems: 'center',
    marginTop: 8,
    gap: 6,
  },
  change: {
    fontSize: 16,
    fontWeight: '500',
  },
});
