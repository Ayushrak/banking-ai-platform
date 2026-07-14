import React, { useState } from 'react';
import { View, ScrollView, StyleSheet } from 'react-native';
import {
  List,
  Switch,
  Divider,
  RadioButton,
  Text,
  Card,
  Title,
} from 'react-native-paper';
import { colors } from '../theme';

export default function SettingsScreen() {
  const [pushNotifications, setPushNotifications] = useState(true);
  const [aiSummaries, setAiSummaries] = useState(true);
  const [language, setLanguage] = useState('en');
  const [newsCategories, setNewsCategories] = useState({
    tech: true,
    sports: true,
    stocks: true,
    jobs: true,
  });

  return (
    <ScrollView style={styles.container}>
      {/* Language Selection */}
      <Card style={styles.card}>
        <Card.Content>
          <Title style={styles.sectionTitle}>Language</Title>
          <Text style={styles.sectionSubtitle}>
            Choose your preferred language for news and summaries
          </Text>
          <RadioButton.Group
            onValueChange={(value) => setLanguage(value)}
            value={language}
          >
            <RadioButton.Item label="English" value="en" />
            <RadioButton.Item label="हिंदी (Hindi)" value="hi" />
            <RadioButton.Item label="தமிழ் (Tamil)" value="ta" />
            <RadioButton.Item label="తెలుగు (Telugu)" value="te" />
            <RadioButton.Item label="বাংলা (Bengali)" value="bn" />
          </RadioButton.Group>
        </Card.Content>
      </Card>

      {/* Notifications */}
      <Card style={styles.card}>
        <Card.Content>
          <Title style={styles.sectionTitle}>Notifications</Title>
          <List.Item
            title="Push Notifications"
            description="Get notified about important updates"
            right={() => (
              <Switch
                value={pushNotifications}
                onValueChange={setPushNotifications}
              />
            )}
          />
          <Divider />
          <List.Item
            title="AI Summaries"
            description="Receive daily AI-generated news summaries"
            right={() => (
              <Switch value={aiSummaries} onValueChange={setAiSummaries} />
            )}
          />
        </Card.Content>
      </Card>

      {/* News Preferences */}
      <Card style={styles.card}>
        <Card.Content>
          <Title style={styles.sectionTitle}>News Categories</Title>
          <Text style={styles.sectionSubtitle}>
            Select categories you want to follow
          </Text>
          <List.Item
            title="Technology"
            description="Latest tech news and updates"
            left={() => <List.Icon icon="hardware-chip-outline" />}
            right={() => (
              <Switch
                value={newsCategories.tech}
                onValueChange={(value) =>
                  setNewsCategories({ ...newsCategories, tech: value })
                }
              />
            )}
          />
          <Divider />
          <List.Item
            title="Sports"
            description="Sports news and scores"
            left={() => <List.Icon icon="football-outline" />}
            right={() => (
              <Switch
                value={newsCategories.sports}
                onValueChange={(value) =>
                  setNewsCategories({ ...newsCategories, sports: value })
                }
              />
            )}
          />
          <Divider />
          <List.Item
            title="Stock Market"
            description="Market updates and analysis"
            left={() => <List.Icon icon="trending-up-outline" />}
            right={() => (
              <Switch
                value={newsCategories.stocks}
                onValueChange={(value) =>
                  setNewsCategories({ ...newsCategories, stocks: value })
                }
              />
            )}
          />
          <Divider />
          <List.Item
            title="Job Notifications"
            description="Government and tech job openings"
            left={() => <List.Icon icon="briefcase-outline" />}
            right={() => (
              <Switch
                value={newsCategories.jobs}
                onValueChange={(value) =>
                  setNewsCategories({ ...newsCategories, jobs: value })
                }
              />
            )}
          />
        </Card.Content>
      </Card>

      {/* About */}
      <Card style={styles.card}>
        <Card.Content>
          <Title style={styles.sectionTitle}>About</Title>
          <List.Item
            title="Version"
            description="1.0.0"
            left={() => <List.Icon icon="information-outline" />}
          />
          <Divider />
          <List.Item
            title="Privacy Policy"
            left={() => <List.Icon icon="shield-checkmark-outline" />}
            right={() => <List.Icon icon="chevron-forward" />}
          />
          <Divider />
          <List.Item
            title="Terms of Service"
            left={() => <List.Icon icon="document-text-outline" />}
            right={() => <List.Icon icon="chevron-forward" />}
          />
        </Card.Content>
      </Card>

      <View style={styles.footer}>
        <Text style={styles.footerText}>
          Built with 💙 using 100% FREE AI Stack
        </Text>
        <Text style={styles.footerSubtext}>
          Ollama • Groq • LangGraph • CrewAI
        </Text>
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
  },
  card: {
    margin: 16,
    marginBottom: 0,
  },
  sectionTitle: {
    fontSize: 18,
    marginBottom: 8,
  },
  sectionSubtitle: {
    fontSize: 14,
    color: colors.textSecondary,
    marginBottom: 12,
  },
  footer: {
    padding: 24,
    alignItems: 'center',
  },
  footerText: {
    fontSize: 14,
    color: colors.textSecondary,
    marginBottom: 4,
  },
  footerSubtext: {
    fontSize: 12,
    color: colors.textSecondary,
  },
});
