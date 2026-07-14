import React from 'react';
import { View, ScrollView, StyleSheet } from 'react-native';
import { Card, Title, Paragraph, Button, Divider, Text } from 'react-native-paper';
import { useQuery } from '@tanstack/react-query';
import { Ionicons } from '@expo/vector-icons';
import { bankingApi } from '../services/api';
import { colors } from '../theme';

export default function BankingScreen() {
  const { data: balance } = useQuery({
    queryKey: ['balance'],
    queryFn: () => bankingApi.getBalance(),
  });

  const { data: transactions } = useQuery({
    queryKey: ['transactions'],
    queryFn: () => bankingApi.getTransactions(5),
  });

  const { data: insights } = useQuery({
    queryKey: ['ai-insights'],
    queryFn: () => bankingApi.getAIInsights(),
  });

  const quickActions = [
    { icon: 'send', label: 'Send Money', color: colors.primary },
    { icon: 'qr-code', label: 'Scan QR', color: colors.secondary },
    { icon: 'card', label: 'Cards', color: colors.accent },
    { icon: 'document-text', label: 'Loans', color: colors.info },
  ];

  return (
    <ScrollView style={styles.container}>
      {/* Balance Card */}
      <Card style={styles.balanceCard}>
        <Card.Content>
          <Text style={styles.balanceLabel}>Available Balance</Text>
          <Title style={styles.balanceAmount}>
            ₹{balance?.data?.balance?.toLocaleString('en-IN') || '2,45,678'}
          </Title>
          <View style={styles.balanceActions}>
            <Button
              mode="contained"
              icon="plus"
              style={styles.balanceButton}
            >
              Add Money
            </Button>
            <Button
              mode="outlined"
              icon="arrow-up"
              style={styles.balanceButton}
            >
              Transfer
            </Button>
          </View>
        </Card.Content>
      </Card>

      {/* Quick Actions */}
      <Card style={styles.card}>
        <Card.Content>
          <Title style={styles.sectionTitle}>Quick Actions</Title>
          <View style={styles.actionsGrid}>
            {quickActions.map((action) => (
              <View key={action.label} style={styles.actionItem}>
                <View
                  style={[
                    styles.actionIcon,
                    { backgroundColor: `${action.color}20` },
                  ]}
                >
                  <Ionicons
                    name={action.icon as any}
                    size={24}
                    color={action.color}
                  />
                </View>
                <Text style={styles.actionLabel}>{action.label}</Text>
              </View>
            ))}
          </View>
        </Card.Content>
      </Card>

      {/* AI Insights */}
      {insights?.data?.insights && (
        <Card style={styles.card}>
          <Card.Content>
            <View style={styles.sectionHeader}>
              <Ionicons name="sparkles" size={20} color={colors.primary} />
              <Title style={styles.sectionTitle}>AI Insights</Title>
            </View>
            <Paragraph style={styles.insightText}>
              {insights.data.insights}
            </Paragraph>
          </Card.Content>
        </Card>
      )}

      {/* Recent Transactions */}
      <Card style={styles.card}>
        <Card.Content>
          <Title style={styles.sectionTitle}>Recent Transactions</Title>
          {transactions?.data?.data?.slice(0, 5).map((txn: any, index: number) => (
            <View key={txn.id || index}>
              <View style={styles.transaction}>
                <View
                  style={[
                    styles.transactionIcon,
                    {
                      backgroundColor:
                        txn.type === 'credit'
                          ? `${colors.success}20`
                          : `${colors.error}20`,
                    },
                  ]}
                >
                  <Ionicons
                    name={
                      txn.type === 'credit'
                        ? 'arrow-down'
                        : 'arrow-up'
                    }
                    size={16}
                    color={txn.type === 'credit' ? colors.success : colors.error}
                  />
                </View>
                <View style={styles.transactionDetails}>
                  <Text style={styles.transactionTitle}>
                    {txn.toVpa || txn.fromVpa}
                  </Text>
                  <Text style={styles.transactionNote}>
                    {txn.note || 'No note'}
                  </Text>
                </View>
                <Text
                  style={[
                    styles.transactionAmount,
                    {
                      color:
                        txn.type === 'credit' ? colors.success : colors.error,
                    },
                  ]}
                >
                  {txn.type === 'credit' ? '+' : '-'}₹
                  {txn.amount.toLocaleString('en-IN')}
                </Text>
              </View>
              {index < 4 && <Divider style={styles.divider} />}
            </View>
          ))}
          <Button mode="text" style={styles.viewAllButton}>
            View All Transactions
          </Button>
        </Card.Content>
      </Card>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
  },
  balanceCard: {
    margin: 16,
    backgroundColor: colors.primary,
  },
  balanceLabel: {
    color: colors.surface,
    opacity: 0.9,
    fontSize: 14,
    marginBottom: 4,
  },
  balanceAmount: {
    color: colors.surface,
    fontSize: 32,
    fontWeight: 'bold',
    marginBottom: 16,
  },
  balanceActions: {
    flexDirection: 'row',
    gap: 12,
  },
  balanceButton: {
    flex: 1,
  },
  card: {
    margin: 16,
    marginTop: 0,
  },
  sectionTitle: {
    fontSize: 18,
    marginBottom: 12,
  },
  sectionHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 8,
    marginBottom: 12,
  },
  actionsGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 16,
  },
  actionItem: {
    alignItems: 'center',
    width: '22%',
  },
  actionIcon: {
    width: 56,
    height: 56,
    borderRadius: 16,
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 8,
  },
  actionLabel: {
    fontSize: 12,
    textAlign: 'center',
    color: colors.text,
  },
  insightText: {
    fontSize: 14,
    lineHeight: 20,
    color: colors.textSecondary,
  },
  transaction: {
    flexDirection: 'row',
    alignItems: 'center',
    paddingVertical: 12,
  },
  transactionIcon: {
    width: 40,
    height: 40,
    borderRadius: 20,
    justifyContent: 'center',
    alignItems: 'center',
    marginRight: 12,
  },
  transactionDetails: {
    flex: 1,
  },
  transactionTitle: {
    fontSize: 14,
    fontWeight: '500',
    color: colors.text,
    marginBottom: 2,
  },
  transactionNote: {
    fontSize: 12,
    color: colors.textSecondary,
  },
  transactionAmount: {
    fontSize: 16,
    fontWeight: '600',
  },
  divider: {
    marginVertical: 4,
  },
  viewAllButton: {
    marginTop: 8,
  },
});
