import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, FlatList, TouchableOpacity, ActivityIndicator } from 'react-native';
import LinearGradient from 'expo-linear-gradient';

const SuperAdminScreen = () => {
  const [tenants, setTenants] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchTenants();
  }, []);

  const fetchTenants = async () => {
    // Simulated API call to Tenant Service
    setTimeout(() => {
      setTenants([
        { id: '1', name: 'Al-Madina Supermarket', status: 'active', revenue: '45.2M' },
        { id: '2', name: 'Baraka Kafe', status: 'active', revenue: '12.8M' },
        { id: '3', name: 'Test Shop (Legacy)', status: 'suspended', revenue: '0' },
      ]);
      setLoading(false);
    }, 1000);
  };

  const toggleStatus = (id) => {
    setTenants(prev => prev.map(t => 
      t.id === id ? { ...t, status: t.status === 'active' ? 'suspended' : 'active' } : t
    ));
  };

  const renderTenant = ({ item }) => (
    <View style={styles.card}>
      <View style={styles.cardHeader}>
        <Text style={styles.shopName}>{item.name}</Text>
        <View style={[styles.badge, { backgroundColor: item.status === 'active' ? '#10b98133' : '#ef444433' }]}>
          <Text style={[styles.badgeText, { color: item.status === 'active' ? '#10b981' : '#ef4444' }]}>
            {item.status.toUpperCase()}
          </Text>
        </View>
      </View>
      
      <View style={styles.statsRow}>
        <View>
          <Text style={styles.statLabel}>Monthly Revenue</Text>
          <Text style={styles.statValue}>{item.revenue} UZS</Text>
        </View>
        <TouchableOpacity 
          style={[styles.btn, { backgroundColor: item.status === 'active' ? '#ef4444' : '#38bdf8' }]}
          onPress={() => toggleStatus(item.id)}
        >
          <Text style={styles.btnText}>{item.status === 'active' ? 'Suspend' : 'Activate'}</Text>
        </TouchableOpacity>
      </View>
    </View>
  );

  return (
    <LinearGradient colors={['#0f172a', '#1e293b']} style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Super Admin 🚀</Text>
        <Text style={styles.subtitle}>Platform Oversight & Tenant Management</Text>
      </View>

      {loading ? (
        <ActivityIndicator size="large" color="#38bdf8" />
      ) : (
        <FlatList
          data={tenants}
          renderItem={renderTenant}
          keyExtractor={item => item.id}
          contentContainerStyle={styles.list}
        />
      )}
    </LinearGradient>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20 },
  header: { marginBottom: 30, marginTop: 40 },
  title: { fontSize: 28, fontWeight: '700', color: '#f8fafc' },
  subtitle: { fontSize: 14, color: '#94a3b8', marginTop: 5 },
  list: { paddingBottom: 20 },
  card: {
    backgroundColor: 'rgba(255, 255, 255, 0.05)',
    borderRadius: 20,
    padding: 20,
    marginBottom: 15,
    borderWidth: 1,
    borderColor: 'rgba(255, 255, 255, 0.1)',
  },
  cardHeader: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 15 },
  shopName: { fontSize: 18, fontWeight: '600', color: '#f8fafc' },
  badge: { paddingHorizontal: 10, paddingVertical: 4, borderRadius: 8 },
  badgeText: { fontSize: 10, fontWeight: '700' },
  statsRow: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
  statLabel: { fontSize: 12, color: '#94a3b8' },
  statValue: { fontSize: 16, fontWeight: '700', color: '#f8fafc', marginTop: 2 },
  btn: { paddingHorizontal: 15, paddingVertical: 10, borderRadius: 12 },
  btnText: { color: 'white', fontWeight: '600', fontSize: 14 }
});

export default SuperAdminScreen;
