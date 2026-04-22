import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, FlatList, TouchableOpacity, TextInput, Dimensions, ActivityIndicator } from 'react-native';
import LinearGradient from 'expo-linear-gradient';
import { CatalogAPI, SalesAPI } from '../api/client';

const { width } = Dimensions.get('window');
const COLUMN_COUNT = width > 1000 ? 5 : 3;

const POSScreen = () => {
  const [products, setProducts] = useState([]);
  const [cart, setCart] = useState([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProducts();
  }, []);

  const fetchProducts = async () => {
    try {
      const response = await CatalogAPI.listProducts();
      setProducts(response.data);
    } catch (error) {
      console.error('Failed to fetch products', error);
      // Fallback for demo if API is empty
      setProducts([
        { id: '1', name: 'Cola 0.5L', price: 6000, category: 'Drinks', color: '#EF4444' },
        { id: '2', name: 'Non (Yopgan)', price: 4000, category: 'Bread', color: '#F59E0B' },
        { id: '3', name: 'Sut 1L', price: 12000, category: 'Dairy', color: '#38BDF8' },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const addToCart = (product) => {
    setCart(prev => {
      const existing = prev.find(item => item.id === product.id);
      if (existing) {
        return prev.map(item => item.id === product.id ? { ...item, qty: item.qty + 1 } : item);
      }
      return [...prev, { ...product, qty: 1 }];
    });
  };

  const total = cart.reduce((sum, item) => sum + (item.price * item.qty), 0);

  const renderProduct = ({ item }) => (
    <TouchableOpacity style={styles.productCard} onPress={() => addToCart(item)}>
      <View style={[styles.productIcon, { backgroundColor: (item.color || '#2563EB') + '15' }]}>
        <Text style={{ fontSize: 24 }}>📦</Text>
      </View>
      <Text style={styles.productName} numberOfLines={1}>{item.name}</Text>
      <Text style={styles.productPrice}>{item.price.toLocaleString()} UZS</Text>
    </TouchableOpacity>
  );

  return (
    <View style={styles.container}>
      <View style={styles.main}>
        {/* Header */}
        <View style={styles.header}>
            <TextInput 
              style={styles.searchBar} 
              placeholder="Mahsulot qidirish yoki skanerlash..." 
              placeholderTextColor="#94A3B8"
              value={search}
              onChangeText={setSearch}
            />
        </View>

        {/* Product Grid */}
        {loading ? (
          <ActivityIndicator size="large" color="#2563EB" style={{ marginTop: 50 }} />
        ) : (
          <FlatList
            data={products.filter(p => p.name.toLowerCase().includes(search.toLowerCase()))}
            renderItem={renderProduct}
            keyExtractor={item => item.id}
            numColumns={COLUMN_COUNT}
            contentContainerStyle={styles.grid}
          />
        )}
      </View>

      {/* Sidebar Cart */}
      <View style={styles.sidebar}>
        <Text style={styles.sidebarTitle}>Savat 🛒</Text>
        
        <FlatList
          data={cart}
          keyExtractor={item => item.id}
          style={styles.cartList}
          renderItem={({ item }) => (
            <View style={styles.cartItem}>
              <View style={{ flex: 1 }}>
                <Text style={styles.cartItemName}>{item.name}</Text>
                <Text style={styles.cartItemDetails}>{item.qty} x {item.price.toLocaleString()}</Text>
              </View>
              <Text style={styles.cartItemTotal}>{(item.qty * item.price).toLocaleString()}</Text>
            </View>
          )}
        />

        <View style={styles.footer}>
          <View style={styles.totalRow}>
            <Text style={styles.totalLabel}>Jami</Text>
            <Text style={styles.totalValue}>{total.toLocaleString()} UZS</Text>
          </View>
          <TouchableOpacity style={styles.checkoutBtn} disabled={cart.length === 0}>
            <Text style={styles.checkoutText}>To'lov (Checkout)</Text>
          </TouchableOpacity>
        </View>
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, flexDirection: 'row', backgroundColor: '#F1F5F9' },
  main: { flex: 1, padding: 20 },
  header: { marginBottom: 20 },
  searchBar: { 
    backgroundColor: '#FFFFFF', 
    borderRadius: 16, 
    padding: 18, 
    color: '#1E293B',
    borderWidth: 1,
    borderColor: '#E2E8F0',
    fontSize: 16
  },
  grid: { paddingBottom: 20 },
  productCard: {
    flex: 1,
    backgroundColor: '#FFFFFF',
    margin: 8,
    borderRadius: 20,
    padding: 20,
    alignItems: 'center',
    borderWidth: 1,
    borderColor: '#E2E8F0',
    shadowColor: '#64748B',
    shadowOpacity: 0.05,
    shadowRadius: 10,
    elevation: 2
  },
  productIcon: { width: 60, height: 60, borderRadius: 15, alignItems: 'center', justifyContent: 'center', marginBottom: 12 },
  productName: { color: '#1E293B', fontSize: 14, fontWeight: '600' },
  productPrice: { color: '#2563EB', fontSize: 13, marginTop: 5, fontWeight: '700' },
  
  sidebar: { width: 380, backgroundColor: '#FFFFFF', borderLeftWidth: 1, borderLeftColor: '#E2E8F0', padding: 25 },
  sidebarTitle: { fontSize: 22, fontWeight: '700', color: '#1E293B', marginBottom: 25 },
  cartList: { flex: 1 },
  cartItem: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 15, paddingBottom: 15, borderBottomWidth: 1, borderBottomColor: '#F1F5F9' },
  cartItemName: { color: '#1E293B', fontSize: 15, fontWeight: '600' },
  cartItemDetails: { color: '#64748B', fontSize: 13, marginTop: 4 },
  cartItemTotal: { color: '#1E293B', fontWeight: '700', fontSize: 16 },
  
  footer: { marginTop: 20, paddingTop: 20, borderTopWidth: 2, borderTopColor: '#F1F5F9' },
  totalRow: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 25 },
  totalLabel: { color: '#64748B', fontSize: 18, fontWeight: '500' },
  totalValue: { color: '#1E293B', fontSize: 28, fontWeight: '800' },
  checkoutBtn: { backgroundColor: '#2563EB', padding: 20, borderRadius: 18, alignItems: 'center', shadowColor: '#2563EB', shadowOpacity: 0.2, shadowRadius: 10 },
  checkoutText: { color: 'white', fontSize: 18, fontWeight: '700' }
});

export default POSScreen;
