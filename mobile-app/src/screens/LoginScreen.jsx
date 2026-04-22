import React, { useState } from 'react';
import { 
  View, 
  Text, 
  StyleSheet, 
  TextInput, 
  TouchableOpacity, 
  ActivityIndicator, 
  Alert, 
  KeyboardAvoidingView, 
  Platform,
  StatusBar,
  SafeAreaView
} from 'react-native';
import { useAuth } from '../context/AuthContext';

const LoginScreen = ({ navigation }) => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const { handleLogin } = useAuth();

  const onLogin = async () => {
    if (!username || !password) {
      Alert.alert('Eslatma', 'Iltimos, foydalanuvchi nomi va parolni kiriting');
      return;
    }

    setLoading(true);
    try {
      const result = await handleLogin(username, password);
      if (result && !result.success) {
        Alert.alert('Xato', result.message || 'Login yoki parol noto\'g\'ri');
      }
    } catch (err) {
      Alert.alert('Xato', 'Server bilan bog\'lanishda xatolik yuz berdi');
    } finally {
      setLoading(false);
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#FFFFFF" />
      <KeyboardAvoidingView 
        behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
        style={styles.content}
      >
        <View style={styles.header}>
          <View style={styles.logoBadge}>
            <Text style={{ fontSize: 40 }}>⚡</Text>
          </View>
          <View style={styles.brandRow}>
            <Text style={styles.brandFast}>Fast</Text>
            <Text style={styles.brandPOS}>POS</Text>
          </View>
          <Text style={styles.tagline}>Tezkor va Oson</Text>
        </View>

        <View style={styles.form}>
          <Text style={styles.title}>Xush kelibsiz</Text>
          <Text style={styles.subtitle}>Tizimga kirish uchun ma'lumotlarni kiriting</Text>

          <View style={styles.inputGroup}>
            <Text style={styles.label}>Foydalanuvchi nomi</Text>
            <TextInput
              style={styles.input}
              placeholder="Foydalanuvchi nomi"
              placeholderTextColor="#94A3B8"
              value={username}
              onChangeText={setUsername}
              autoCapitalize="none"
            />
          </View>

          <View style={styles.inputGroup}>
            <Text style={styles.label}>Parol</Text>
            <TextInput
              style={styles.input}
              placeholder="••••••••"
              placeholderTextColor="#94A3B8"
              secureTextEntry
              value={password}
              onChangeText={setPassword}
            />
          </View>

          <TouchableOpacity 
            style={styles.loginBtn}
            onPress={onLogin}
            disabled={loading}
          >
            {loading ? (
              <ActivityIndicator color="#FFFFFF" />
            ) : (
              <Text style={styles.loginBtnText}>KIRISH</Text>
            )}
          </TouchableOpacity>

          <View style={styles.footer}>
            <Text style={styles.footerText}>Hisobingiz yo'qmi? </Text>
            <TouchableOpacity onPress={() => navigation.navigate('Register')}>
              <Text style={styles.registerLink}>Ro'yxatdan o'tish</Text>
            </TouchableOpacity>
          </View>
        </View>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#FFFFFF' },
  content: { flex: 1, padding: 24, justifyContent: 'center' },
  header: { alignItems: 'center', marginBottom: 40 },
  logoBadge: { 
    width: 80, height: 80, backgroundColor: '#003B73', 
    borderRadius: 20, justifyContent: 'center', alignItems: 'center',
    marginBottom: 15
  },
  brandRow: { flexDirection: 'row' },
  brandFast: { color: '#003B73', fontSize: 36, fontWeight: '900' },
  brandPOS: { color: '#FACC15', fontSize: 36, fontWeight: '900' },
  tagline: { color: '#64748B', fontSize: 14, fontWeight: '700', letterSpacing: 2, marginTop: 4 },
  form: { width: '100%' },
  title: { fontSize: 26, fontWeight: '800', color: '#1E293B', marginBottom: 8 },
  subtitle: { fontSize: 15, color: '#64748B', marginBottom: 30 },
  inputGroup: { marginBottom: 20 },
  label: { fontSize: 14, fontWeight: '700', color: '#475569', marginBottom: 8 },
  input: { 
    backgroundColor: '#F8FAFC', borderRadius: 12, height: 56, 
    paddingHorizontal: 16, fontSize: 16, borderWidth: 1, borderColor: '#E2E8F0',
    color: '#1E293B'
  },
  loginBtn: { 
    backgroundColor: '#003B73', height: 60, borderRadius: 12, 
    justifyContent: 'center', alignItems: 'center', marginTop: 10
  },
  loginBtnText: { color: '#FFFFFF', fontSize: 18, fontWeight: '800' },
  footer: { flexDirection: 'row', justifyContent: 'center', marginTop: 30 },
  footerText: { color: '#64748B', fontSize: 15 },
  registerLink: { color: '#003B73', fontSize: 15, fontWeight: '800' }
});

export default LoginScreen;
