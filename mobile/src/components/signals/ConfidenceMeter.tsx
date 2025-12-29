import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { COLORS } from '../../utils/colors';

interface ConfidenceMeterProps {
  confidence: number; // 0 to 1
}

export default function ConfidenceMeter({ confidence }: ConfidenceMeterProps) {
  const percentage = Math.round(confidence * 100);

  const getColor = () => {
    if (percentage >= 70) return COLORS.success;
    if (percentage >= 50) return COLORS.warning;
    return COLORS.textSecondary;
  };

  return (
    <View style={styles.container}>
      <View style={styles.labelRow}>
        <Text style={styles.label}>Confidence</Text>
        <Text style={[styles.percentage, { color: getColor() }]}>
          {percentage}%
        </Text>
      </View>
      <View style={styles.track}>
        <View
          style={[
            styles.fill,
            {
              width: `${percentage}%`,
              backgroundColor: getColor(),
            },
          ]}
        />
      </View>
      <Text style={styles.hint}>
        {percentage >= 70
          ? 'High confidence - multiple indicators agree'
          : percentage >= 50
          ? 'Moderate confidence - some agreement'
          : 'Low confidence - mixed signals'}
      </Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    marginVertical: 12,
  },
  labelRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 8,
  },
  label: {
    color: 'rgba(255,255,255,0.8)',
    fontSize: 14,
  },
  percentage: {
    fontSize: 18,
    fontWeight: '700',
  },
  track: {
    height: 8,
    backgroundColor: 'rgba(255,255,255,0.2)',
    borderRadius: 4,
    overflow: 'hidden',
  },
  fill: {
    height: '100%',
    borderRadius: 4,
  },
  hint: {
    color: 'rgba(255,255,255,0.6)',
    fontSize: 12,
    marginTop: 6,
  },
});
