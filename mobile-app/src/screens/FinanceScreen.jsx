import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, ScrollView, TouchableOpacity, ActivityIndicator } from 'react-native';
import { FinanceAPI } from '../api/client';

const FinanceScreen = () => {
  const [stats, setStats] = useState({
    revenue: '0',
    profit: '0',
    expenses: '0',
    margin: '0%'
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await FinanceAPI.getStats();
      // Assume the API returns { total_revenue, net_profit, expenses, margin }
      setStats({
        revenue: response.data.total_revenue?.toLocaleString() || '0',
        profit: response.data.net_profit?.toLocaleString() || '0',
        expenses: response.data.expenses?.toLocaleString() || '0',
        margin: response.data.margin || '0%'
      });
    } catch (error) {
      console.error('Failed to fetch stats', error);
      // Demo fallbacks
      setStats({ revenue: '45,200', profit: '12,850', expenses: '32,350', margin: '28.4%' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <View style={styles.container}>
      <ScrollView contentContainerStyle={styles.scroll}>
        <View style={styles.header}>
          <Text style={styles.title}>Moliya & Hisobotlar 💰</Text>
          <Text style={styles.subtitle}>Sizning biznesingiz raqamlarda</Text>
        </View>

        {loading ? (
             <ActivityIndicator size="large" color="#2563EB" />
        ) : (
          <>
            {/* KPI Cards */}
            <View style={styles.statsGrid}>
              <View style={[styles.statCard, { borderLeftColor: '#2563EB' }]}>
                <Text style={styles.statLabel}>Monthly Revenue</Text>
                <Text style={styles.statValue}>{stats.revenue} UZS</Text>
                <Text style={styles.statTrend}>+12.5% vs last month</Text>
              </View>
              <View style={[styles.statCard, { borderLeftColor: '#10B981' }]}>
                <Text style={styles.statLabel}>Net Profit</Text>
                <Text style={styles.statValue}>{stats.profit} UZS</Text>
                <Text style={styles.statTrend}>Muvaffaqiyatli</Text>
              </View>
            </View>

            {/* Expense Chart Simulation */}
            <View style={styles.section}>
              <Text style={styles.sectionTitle}>Xarajatlar Strukturasi</Text>
              <View style={styles.whiteCard}>
                <View style={styles.expenseRow}>
                  <Text style={styles.expenseLabel}>🏢 Ijara</Text>
                  <View style={styles.progressContainer}>
                    <View style={[styles.progressBar, { width: '45%', backgroundColor: '#6366F1' }]} />
                  </View>
                  <Text style={styles.expenseVal}>12.5M</Text>
                </View>
                <View style={styles.expenseRow}>
                  <Text style={styles.expenseLabel}>👥 Oyliklar</Text>
                  <View style={styles.progressContainer}>
                    <View style={[styles.progressBar, { width: '30%', backgroundColor: '#2563EB' }]} />
                  </View>
                  <Text style={styles.expenseVal}>8.2M</Text>
                </View>
              </View>
            </View>

            <View style={styles.actions}>
              <TouchableOpacity style={styles.primaryBtn}>
                <Text style={styles.btnText}>+ Harajat kiritish</Text>
              </TouchableOpacity>
              <TouchableOpacity style={styles.secondaryBtn}>
                <Text style={styles.secondaryBtnText}>Hisobotni ko'rish (Full Report)</Text>
              </TouchableOpacity>
            </View>
          </>
        )}
      </ScrollView>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#F8FAFC' },
  scroll: { padding: 25 },
  header: { marginBottom: 35, marginTop: 20 },
  title: { fontSize: 28, fontWeight: '800', color: '#1E293B' },
  subtitle: { fontSize: 15, color: '#64748B', marginTop: 6 },
  statsGrid: { flexDirection: 'row', gap: 20, marginBottom: 30 },
  statCard: { 
    flex: 1, 
    backgroundColor: '#FFFFFF', 
    padding: 20, 
    borderRadius: 22, 
    borderLeftWidth: 5,
    shadowColor: '#64748B', shadowOpacity: 0.08, shadowRadius: 15, elevation: 3
  },
  statLabel: { fontSize: 13, color: '#64748B', fontWeight: '600' },
  statValue: { fontSize: 18, fontWeight: '800', color: '#1E293B', marginVertical: 8 },
  statTrend: { fontSize: 11, color: '#10B981', fontWeight: '600' },
  section: { marginBottom: 30 },
  sectionTitle: { fontSize: 20, fontWeight: '700', color: '#1E293B', marginBottom: 15 },
  whiteCard: { 
    backgroundColor: '#FFFFFF', 
    borderRadius: 24, 
    padding: 25, 
    shadowColor: '#64748B', shadowOpacity: 0.05, shadowRadius: 10 
  },
  expenseRow: { flexDirection: 'row', alignItems: 'center', gap: 12, marginBottom: 20 },
  expenseLabel: { width: 100, fontSize: 14, color: '#475569', fontWeight: '500' },
  progressContainer: { flex: 1, height: 8, backgroundColor: '#F1F5F9', borderRadius: 4 },
  progressBar: { height: '100%', borderRadius: 4 },
  expenseVal: { width: 50, fontSize: 13, color: '#1E293B', fontWeight: '600', textAlign: 'right' },
  actions: { gap: 15, marginBottom: 50 },
  primaryBtn: { backgroundColor: '#2563EB', padding: 20, borderRadius: 18, alignItems: 'center' },
  btnText: { color: 'white', fontSize: 16, fontWeight: '700' },
  secondaryBtn: { backgroundColor: '#FFFFFF', borderWide: 1, borderColor: '#E2E8F0', padding: 18, borderRadius: 18, alignItems: 'center', borderWidth: 1 },
  secondaryBtnText: { color: '#1E293B', fontSize: 15, fontWeight: '600' }
});

export default FinanceScreen;
