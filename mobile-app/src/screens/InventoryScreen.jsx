import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, FlatList, TouchableOpacity, TextInput, ActivityIndicator } from 'react-native';
import { CatalogAPI } from '../api/client';

const InventoryScreen = () => {
  const [stock, setStock] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');

  useEffect(() => {
    fetchInventory();
  }, []);

  const fetchInventory = async () => {
    try {
      const response = await CatalogAPI.listProducts();
      setStock(response.data.map(item => ({
        ...item,
        status: (item.stock || 20) < 10 ? 'Low' : 'OK'
      })));
    } catch (error) {
      console.error('Inventory fetch failed', error);
      // Fallback
      setStock([
        { id: '1', name: 'Cola 0.5L', stock: 45, unit: 'dona', category: 'Drinks', status: 'OK' },
        { id: '2', name: 'Non (Yopgan)', stock: 8, unit: 'dona', category: 'Bread', status: 'Low' },
        { id: '3', name: 'Sut 1L', stock: 12, unit: 'Litr', category: 'Dairy', status: 'OK' },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const renderItem = ({ item }) => (
    <View style={styles.card}>
      <View style={styles.cardMain}>
        <View style={styles.info}>
          <Text style={styles.itemName}>{item.name}</Text>
          <Text style={styles.itemCat}>{item.category} • {item.unit || 'unit'}</Text>
        </View>
        <View style={styles.stockInfo}>
          <Text style={[styles.stockVal, { color: item.status === 'Low' ? '#EF4444' : '#1E293B' }]}>
            {item.stock}
          </Text>
          <View style={[styles.badge, { backgroundColor: item.status === 'Low' ? '#FEE2E2' : '#F1F5F9' }]}>
            <Text style={[styles.badgeText, { color: item.status === 'Low' ? '#EF4444' : '#64748B' }]}>
              {item.status}
            </Text>
          </View>
        </View>
      </View>
    </View>
  );

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Ombor & Mahsulotlar 📦</Text>
        <TextInput 
          style={styles.search} 
          placeholder="Mahsulot nomi yoki SKU..." 
          placeholderTextColor="#94A3B8"
          value={search}
          onChangeText={setSearch}
        />
      </View>

      {loading ? (
        <ActivityIndicator size="large" color="#2563EB" style={{ marginTop: 50 }} />
      ) : (
        <FlatList
          data={stock.filter(s => s.name.toLowerCase().includes(search.toLowerCase()))}
          renderItem={renderItem}
          keyExtractor={item => item.id}
          contentContainerStyle={styles.list}
        />
      )}

      <TouchableOpacity style={styles.fab}>
        <Text style={styles.fabText}>+</Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#F8FAFC' },
  header: { padding: 25, backgroundColor: '#FFFFFF', borderBottomWidth: 1, borderBottomColor: '#E2E8F0' },
  title: { fontSize: 24, fontWeight: '800', color: '#1E293B', marginBottom: 20, marginTop: 20 },
  search: { backgroundColor: '#F1F5F9', borderRadius: 14, padding: 15, color: '#1E293B', borderWide: 1, borderStyle: 'solid', borderColor: '#E2E8F0' },
  list: { padding: 20 },
  card: { 
    backgroundColor: '#FFFFFF', 
    borderRadius: 20, 
    marginBottom: 15, 
    padding: 20,
    shadowColor: '#64748B', shadowOpacity: 0.05, shadowRadius: 10, elevation: 2,
    borderWidth: 1, borderColor: '#F1F5F9'
  },
  cardMain: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
  itemName: { fontSize: 16, fontWeight: '700', color: '#1E293B' },
  itemCat: { fontSize: 13, color: '#64748B', marginTop: 4 },
  stockInfo: { alignItems: 'flex-end' },
  stockVal: { fontSize: 20, fontWeight: '800', marginBottom: 5 },
  badge: { paddingHorizontal: 10, paddingVertical: 4, borderRadius: 8 },
  badgeText: { fontSize: 11, fontWeight: '700' },
  fab: { 
    position: 'absolute', right: 25, bottom: 25, 
    width: 65, height: 65, borderRadius: 32.5, 
    backgroundColor: '#2563EB', justifyContent: 'center', alignItems: 'center',
    shadowColor: '#2563EB', shadowOpacity: 0.4, shadowRadius: 15, elevation: 5
  },
  fabText: { color: 'white', fontSize: 30, fontWeight: '600' }
});

export default InventoryScreen;
