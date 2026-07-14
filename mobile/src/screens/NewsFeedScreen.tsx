import React, { useState } from 'react';
import {
  View,
  ScrollView,
  RefreshControl,
  StyleSheet,
  TouchableOpacity,
} from 'react-native';
import {
  Card,
  Title,
  Paragraph,
  Chip,
  ActivityIndicator,
  Text,
  Button,
} from 'react-native-paper';
import { useQuery } from '@tanstack/react-query';
import { Ionicons } from '@expo/vector-icons';
import { newsApi } from '../services/api';
import { colors } from '../theme';
import { formatDistanceToNow } from 'date-fns';

type NewsCategory = 'tech' | 'sports' | 'stocks' | 'jobs' | 'digest';

export default function NewsFeedScreen() {
  const [activeCategory, setActiveCategory] = useState<NewsCategory>('digest');
  const [refreshing, setRefreshing] = useState(false);

  const { data: digestData, isLoading: digestLoading, refetch: refetchDigest } = useQuery({
    queryKey: ['daily-digest'],
    queryFn: () => newsApi.getDailyDigest('en'),
    enabled: activeCategory === 'digest',
  });

  const { data: techNews, isLoading: techLoading, refetch: refetchTech } = useQuery({
    queryKey: ['tech-news'],
    queryFn: () => newsApi.getTechNews(),
    enabled: activeCategory === 'tech',
  });

  const { data: sportsNews, isLoading: sportsLoading, refetch: refetchSports } = useQuery({
    queryKey: ['sports-news'],
    queryFn: () => newsApi.getSportsNews(),
    enabled: activeCategory === 'sports',
  });

  const { data: stocksNews, isLoading: stocksLoading, refetch: refetchStocks } = useQuery({
    queryKey: ['stocks-news'],
    queryFn: () => newsApi.getStockNews(),
    enabled: activeCategory === 'stocks',
  });

  const { data: jobsNews, isLoading: jobsLoading, refetch: refetchJobs } = useQuery({
    queryKey: ['jobs-news'],
    queryFn: () => newsApi.getJobNotifications(),
    enabled: activeCategory === 'jobs',
  });

  const onRefresh = async () => {
    setRefreshing(true);
    switch (activeCategory) {
      case 'digest':
        await refetchDigest();
        break;
      case 'tech':
        await refetchTech();
        break;
      case 'sports':
        await refetchSports();
        break;
      case 'stocks':
        await refetchStocks();
        break;
      case 'jobs':
        await refetchJobs();
        break;
    }
    setRefreshing(false);
  };

  const categories = [
    { id: 'digest', label: 'AI Digest', icon: 'sparkles' },
    { id: 'tech', label: 'Tech', icon: 'hardware-chip' },
    { id: 'sports', label: 'Sports', icon: 'football' },
    { id: 'stocks', label: 'Stocks', icon: 'trending-up' },
    { id: 'jobs', label: 'Jobs', icon: 'briefcase' },
  ];

  const getCurrentNews = () => {
    switch (activeCategory) {
      case 'digest':
        return digestData?.data?.digest || [];
      case 'tech':
        return techNews?.data?.articles || [];
      case 'sports':
        return sportsNews?.data?.articles || [];
      case 'stocks':
        return stocksNews?.data?.articles || [];
      case 'jobs':
        return jobsNews?.data?.jobs || [];
      default:
        return [];
    }
  };

  const isLoading =
    digestLoading || techLoading || sportsLoading || stocksLoading || jobsLoading;

  return (
    <View style={styles.container}>
      {/* Category Pills */}
      <ScrollView
        horizontal
        showsHorizontalScrollIndicator={false}
        style={styles.categoryScroll}
        contentContainerStyle={styles.categoryContainer}
      >
        {categories.map((cat) => (
          <Chip
            key={cat.id}
            selected={activeCategory === cat.id}
            onPress={() => setActiveCategory(cat.id as NewsCategory)}
            style={[
              styles.categoryChip,
              activeCategory === cat.id && styles.categoryChipActive,
            ]}
            textStyle={
              activeCategory === cat.id && { color: colors.surface }
            }
            icon={cat.icon}
          >
            {cat.label}
          </Chip>
        ))}
      </ScrollView>

      {/* News Feed */}
      <ScrollView
        style={styles.newsScroll}
        refreshControl={
          <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
        }
      >
        {isLoading ? (
          <View style={styles.loadingContainer}>
            <ActivityIndicator size="large" color={colors.primary} />
            <Text style={styles.loadingText}>Loading latest updates...</Text>
          </View>
        ) : (
          <>
            {/* AI Digest Banner */}
            {activeCategory === 'digest' && (
              <Card style={styles.digestBanner}>
                <Card.Content>
                  <View style={styles.digestHeader}>
                    <Ionicons
                      name="sparkles"
                      size={24}
                      color={colors.primary}
                    />
                    <Title style={styles.digestTitle}>
                      Your AI-Powered Daily Digest
                    </Title>
                  </View>
                  <Paragraph style={styles.digestSubtitle}>
                    Personalized summaries in your preferred language
                  </Paragraph>
                </Card.Content>
              </Card>
            )}

            {/* News Cards */}
            {getCurrentNews().length === 0 ? (
              <Card style={styles.emptyCard}>
                <Card.Content>
                  <View style={styles.emptyContainer}>
                    <Ionicons
                      name="newspaper-outline"
                      size={64}
                      color={colors.textSecondary}
                    />
                    <Text style={styles.emptyText}>No updates available</Text>
                    <Button mode="contained" onPress={onRefresh} style={styles.refreshButton}>
                      Refresh
                    </Button>
                  </View>
                </Card.Content>
              </Card>
            ) : (
              getCurrentNews().map((item: any, index: number) => (
                <Card key={index} style={styles.newsCard}>
                  <Card.Content>
                    {/* Category Badge */}
                    {item.category && (
                      <Chip
                        mode="flat"
                        style={[
                          styles.badge,
                          { backgroundColor: getCategoryColor(item.category) },
                        ]}
                        textStyle={{ color: colors.surface, fontSize: 10 }}
                      >
                        {item.category.toUpperCase()}
                      </Chip>
                    )}

                    {/* Title */}
                    <Title style={styles.newsTitle}>
                      {item.title || item.headline}
                    </Title>

                    {/* AI Summary */}
                    <Paragraph style={styles.newsSummary}>
                      {item.ai_summary || item.summary || item.description}
                    </Paragraph>

                    {/* Metadata */}
                    <View style={styles.metadata}>
                      {item.source && (
                        <Text style={styles.metadataText}>
                          <Ionicons name="globe-outline" size={12} />
                          {' '}{item.source}
                        </Text>
                      )}
                      {item.timestamp && (
                        <Text style={styles.metadataText}>
                          <Ionicons name="time-outline" size={12} />
                          {' '}{formatDistanceToNow(new Date(item.timestamp), {
                            addSuffix: true,
                          })}
                        </Text>
                      )}
                    </View>

                    {/* Actions */}
                    <View style={styles.actions}>
                      <TouchableOpacity style={styles.actionButton}>
                        <Ionicons name="bookmark-outline" size={20} color={colors.primary} />
                      </TouchableOpacity>
                      <TouchableOpacity style={styles.actionButton}>
                        <Ionicons name="share-outline" size={20} color={colors.primary} />
                      </TouchableOpacity>
                      <TouchableOpacity style={styles.actionButton}>
                        <Ionicons name="volume-high-outline" size={20} color={colors.primary} />
                      </TouchableOpacity>
                    </View>
                  </Card.Content>
                </Card>
              ))
            )}
          </>
        )}
      </ScrollView>
    </View>
  );
}

function getCategoryColor(category: string): string {
  const colors_map: Record<string, string> = {
    tech: '#3b82f6',
    sports: '#10b981',
    stocks: '#f59e0b',
    jobs: '#8b5cf6',
    default: '#6b7280',
  };
  return colors_map[category] || colors_map.default;
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
  },
  categoryScroll: {
    flexGrow: 0,
    backgroundColor: colors.surface,
    borderBottomWidth: 1,
    borderBottomColor: colors.border,
  },
  categoryContainer: {
    padding: 12,
    gap: 8,
  },
  categoryChip: {
    marginRight: 8,
  },
  categoryChipActive: {
    backgroundColor: colors.primary,
  },
  newsScroll: {
    flex: 1,
  },
  loadingContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    paddingVertical: 60,
  },
  loadingText: {
    marginTop: 12,
    color: colors.textSecondary,
  },
  digestBanner: {
    margin: 16,
    marginBottom: 8,
    backgroundColor: `${colors.primary}15`,
  },
  digestHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 8,
    marginBottom: 8,
  },
  digestTitle: {
    fontSize: 18,
    color: colors.primary,
  },
  digestSubtitle: {
    fontSize: 13,
    color: colors.textSecondary,
  },
  newsCard: {
    margin: 16,
    marginTop: 8,
    marginBottom: 8,
  },
  badge: {
    alignSelf: 'flex-start',
    marginBottom: 8,
    height: 22,
  },
  newsTitle: {
    fontSize: 16,
    fontWeight: '600',
    marginBottom: 8,
    color: colors.text,
  },
  newsSummary: {
    fontSize: 14,
    lineHeight: 20,
    color: colors.textSecondary,
    marginBottom: 12,
  },
  metadata: {
    flexDirection: 'row',
    gap: 16,
    marginBottom: 12,
  },
  metadataText: {
    fontSize: 12,
    color: colors.textSecondary,
  },
  actions: {
    flexDirection: 'row',
    gap: 16,
    paddingTop: 8,
    borderTopWidth: 1,
    borderTopColor: colors.border,
  },
  actionButton: {
    padding: 4,
  },
  emptyCard: {
    margin: 16,
  },
  emptyContainer: {
    alignItems: 'center',
    paddingVertical: 40,
  },
  emptyText: {
    marginTop: 16,
    marginBottom: 16,
    fontSize: 16,
    color: colors.textSecondary,
  },
  refreshButton: {
    marginTop: 8,
  },
});
