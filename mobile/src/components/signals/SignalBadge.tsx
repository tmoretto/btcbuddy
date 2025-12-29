import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { SignalType } from '../../types/signal';
import { SIGNAL_LABELS, SIGNAL_EMOJIS } from '../../utils/constants';
import { COLORS } from '../../utils/colors';

interface SignalBadgeProps {
  type: SignalType;
  size?: 'small' | 'medium' | 'large';
}

export default function SignalBadge({ type, size = 'medium' }: SignalBadgeProps) {
  const getBackgroundColor = () => {
    if (type.includes('buy')) return COLORS.success;
    if (type.includes('sell')) return COLORS.error;
    return COLORS.textSecondary;
  };

  const sizeStyles = {
    small: { paddingHorizontal: 8, paddingVertical: 4, fontSize: 12 },
    medium: { paddingHorizontal: 12, paddingVertical: 6, fontSize: 14 },
    large: { paddingHorizontal: 16, paddingVertical: 8, fontSize: 16 },
  };

  const { paddingHorizontal, paddingVertical, fontSize } = sizeStyles[size];

  return (
    <View
      style={[
        styles.badge,
        {
          backgroundColor: getBackgroundColor(),
          paddingHorizontal,
          paddingVertical,
        },
      ]}
    >
      <Text style={[styles.emoji, { fontSize }]}>{SIGNAL_EMOJIS[type]}</Text>
      <Text style={[styles.label, { fontSize }]}>{SIGNAL_LABELS[type]}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  badge: {
    flexDirection: 'row',
    alignItems: 'center',
    borderRadius: 20,
    gap: 4,
  },
  emoji: {
    color: '#fff',
  },
  label: {
    color: '#fff',
    fontWeight: '600',
  },
});
