import React, { useState } from 'react';
import { View, Text, StyleSheet, FlatList, TouchableOpacity, TextInput } from 'react-native';

const CustomerScreen = () => {
  const [customers, setCustomers] = useState([
    { id: '1', name: 'Azizov Shokir', phone: '+998 90 123 45 67', points: 1250, visits: 12 },
    { id: '2', name: 'Malika Karimova', phone: '+998 93 555 11 22', points: 450, visits: 4 },
    { id: '3', name: 'Dostonbek Aliyev', phone: '+998 94 333 44 55', points: 2800, visits: 25 },
  ]);

  const renderItem = ({ item }) => (
    <TouchableOpacity style={styles.card}>
      <View style={styles.avatar}>
        <Text style={styles.avatarText}>{item.name[0]}</Text>
      </View>
      <View style={styles.info}>
        <Text style={styles.name}>{item.name}</Text>
        <Text style={styles.phone}>{item.phone}</Text>
      </View>
      <View style={styles.stats}>
        <Text style={styles.points}>{item.points} pts</Text>
        <Text style={styles.visits}>{item.visits} visits</Text>
      </View>
    </TouchableOpacity>
  );

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Mijozlar Bazasi (CRM) 👥</Text>
        <TextInput 
          style={styles.search}
          placeholder="Ism yoki telefon orqali qidirish..."
          placeholderTextColor="#94A3B8"
        />
      </View>

      <FlatList
        data={customers}
        renderItem={renderItem}
        keyExtractor={item => item.id}
        contentContainerStyle={styles.list}
      />

      <TouchableOpacity style={styles.addBtn}>
        <Text style={styles.addBtnText}>+ Yangi mijoz</Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#F8FAFC' },
  header: { padding: 25, backgroundColor: '#FFFFFF', borderBottomWidth: 1, borderBottomColor: '#E2E8F0' },
  title: { fontSize: 24, fontWeight: '800', color: '#1E293B', marginBottom: 20, marginTop: 20 },
  search: { backgroundColor: '#F1F5F9', borderRadius: 14, padding: 15, color: '#1E293B' },
  list: { padding: 20 },
  card: { 
    flexDirection: 'row', 
    alignItems: 'center', 
    backgroundColor: '#FFFFFF', 
    borderRadius: 20, 
    padding: 15, 
    marginBottom: 12,
    borderWidth: 1,
    borderColor: '#F1F5F9',
    shadowColor: '#64748B', shadowOpacity: 0.03, shadowRadius: 10
  },
  avatar: { width: 50, height: 50, borderRadius: 25, backgroundColor: '#2563EB', justifyContent: 'center', alignItems: 'center' },
  avatarText: { color: 'white', fontSize: 18, fontWeight: '700' },
  info: { flex: 1, marginLeft: 15 },
  name: { fontSize: 16, fontWeight: '700', color: '#1E293B' },
  phone: { fontSize: 13, color: '#64748B', marginTop: 2 },
  stats: { alignItems: 'flex-end' },
  points: { fontSize: 14, fontWeight: '700', color: '#10B981' },
  visits: { fontSize: 11, color: '#64748B', marginTop: 2 },
  addBtn: {
    position: 'absolute', bottom: 25, right: 25, left: 25,
    backgroundColor: '#2563EB', padding: 18, borderRadius: 16, alignItems: 'center',
    shadowColor: '#2563EB', shadowOpacity: 0.3, shadowRadius: 10
  },
  addBtnText: { color: 'white', fontSize: 16, fontWeight: '700' }
});

export default CustomerScreen;
