import React from 'react';
import { View, StyleSheet } from 'react-native';
import { Card, Title, Paragraph, Button } from 'react-native-paper';
import { Ionicons } from '@expo/vector-icons';
import { colors } from '../theme';

export default function AIAssistantScreen() {
  return (
    <View style={styles.container}>
      <Card style={styles.card}>
        <Card.Content style={styles.content}>
          <Ionicons name="chatbubble-ellipses" size={64} color={colors.primary} />
          <Title style={styles.title}>AI Banking Assistant</Title>
          <Paragraph style={styles.description}>
            Ask questions about banking, get personalized advice, and manage your
            finances with AI-powered assistance.
          </Paragraph>
          <Button mode="contained" style={styles.button}>
            Start Chat
          </Button>
        </Card.Content>
      </Card>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
    justifyContent: 'center',
    padding: 16,
  },
  card: {
    padding: 16,
  },
  content: {
    alignItems: 'center',
  },
  title: {
    marginTop: 16,
    marginBottom: 8,
    textAlign: 'center',
  },
  description: {
    textAlign: 'center',
    marginBottom: 24,
    color: colors.textSecondary,
  },
  button: {
    paddingHorizontal: 24,
  },
});
