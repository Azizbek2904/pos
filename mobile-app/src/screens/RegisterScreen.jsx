import React, { useState } from 'react';
import { 
  View, 
  Text, 
  StyleSheet, 
  TextInput, 
  TouchableOpacity, 
  ScrollView, 
  ActivityIndicator,
  KeyboardAvoidingView,
  Platform,
  StatusBar,
  SafeAreaView
} from 'react-native';
import { AuthAPI } from '../api/client';

const RegisterScreen = ({ navigation }) => {
  const [formData, setFormData] = useState({
    username: '',
    email: '',
    password: '',
    full_name: '',
    company_name: '',
  });
  const [loading, setLoading] = useState(false);
  const [isSuccess, setIsSuccess] = useState(false);
  const [error, setError] = useState('');

  const onRegister = async () => {
    if (!formData.username || !formData.password || !formData.email || !formData.full_name) {
      setError('Iltimos, barcha majburiy maydonlarni to\'ldiring');
      return;
    }

    setError('');
    setLoading(true);
    try {
      await AuthAPI.register({
        username: formData.username,
        email: formData.email,
        password: formData.password,
        full_name: formData.full_name,
        company_id: null 
      });
      
      setIsSuccess(true);
    } catch (err) {
      setError(err.response?.data?.detail || 'Ro\'yxatdan o\'tishda xatolik yuz berdi');
    } finally {
      setLoading(false);
    }
  };

  if (isSuccess) {
    return (
      <SafeAreaView style={styles.container}>
        <View style={styles.successContent}>
          <View style={styles.successIconBadge}>
            <Text style={{ fontSize: 50 }}>✅</Text>
          </View>
          <Text style={styles.successTitle}>Muvaffaqiyat!</Text>
          <Text style={styles.successSubtitle}>
            Siz muvaffaqiyatli ro'yxatdan o'tdingiz.{"\n"}Endi tizimga kirishingiz mumkin.
          </Text>
          <TouchableOpacity 
            style={styles.successButton}
            onPress={() => navigation.navigate('Login')}
          >
            <Text style={styles.successButtonText}>LOGINGA O'TISH</Text>
          </TouchableOpacity>
        </View>
      </SafeAreaView>
    );
  }

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#FFFFFF" />
      <KeyboardAvoidingView
        behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
        style={{ flex: 1 }}
      >
        <ScrollView contentContainerStyle={styles.scroll} showsVerticalScrollIndicator={false}>
          <View style={styles.header}>
            <View style={styles.logoRow}>
              <Text style={{ fontSize: 32 }}>⚡</Text>
              <Text style={styles.brandFast}>Fast</Text>
              <Text style={styles.brandPOS}>POS</Text>
            </View>
            <Text style={styles.tagline}>Tezkor va Oson</Text>
          </View>

          <View style={styles.form}>
            <Text style={styles.title}>Ro'yxatdan o'tish</Text>
            <Text style={styles.subtitle}>Biznesingizni yangi bosqichga olib chiqing</Text>

            {error ? <Text style={styles.errorText}>{error}</Text> : null}

            <View style={styles.inputGroup}>
              <Text style={styles.label}>Tashkilot / Do'kon nomi</Text>
              <TextInput
                style={styles.input}
                placeholder="Baraka Market"
                placeholderTextColor="#94A3B8"
                onChangeText={(val) => setFormData({...formData, company_name: val})}
              />
            </View>

            <View style={styles.inputGroup}>
              <Text style={styles.label}>F.I.SH (Egasi)</Text>
              <TextInput
                style={styles.input}
                placeholder="Alisher Usmonov"
                placeholderTextColor="#94A3B8"
                onChangeText={(val) => setFormData({...formData, full_name: val})}
              />
            </View>

            <View style={styles.inputGroup}>
              <Text style={styles.label}>Foydalanuvchi nomi</Text>
              <TextInput
                style={styles.input}
                placeholder="admin_pos"
                placeholderTextColor="#94A3B8"
                autoCapitalize="none"
                onChangeText={(val) => setFormData({...formData, username: val})}
              />
            </View>

            <View style={styles.inputGroup}>
              <Text style={styles.label}>Email manzil</Text>
              <TextInput
                style={styles.input}
                placeholder="info@fastpos.uz"
                placeholderTextColor="#94A3B8"
                keyboardType="email-address"
                autoCapitalize="none"
                onChangeText={(val) => setFormData({...formData, email: val})}
              />
            </View>

            <View style={styles.inputGroup}>
              <Text style={styles.label}>Parol</Text>
              <TextInput
                style={styles.input}
                placeholder="••••••••"
                placeholderTextColor="#94A3B8"
                secureTextEntry
                onChangeText={(val) => setFormData({...formData, password: val})}
              />
            </View>

            <TouchableOpacity 
              style={styles.regBtn}
              onPress={onRegister}
              disabled={loading}
            >
              {loading ? (
                <ActivityIndicator color="#FFFFFF" />
              ) : (
                <Text style={styles.regBtnText}>HISOB YARATISH</Text>
              )}
            </TouchableOpacity>

            <View style={styles.footer}>
              <Text style={styles.footerText}>Hisobingiz bormi? </Text>
              <TouchableOpacity onPress={() => navigation.navigate('Login')}>
                <Text style={styles.loginLink}>Kirish</Text>
              </TouchableOpacity>
            </View>
          </View>
        </ScrollView>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#FFFFFF' },
  scroll: { padding: 24, paddingVertical: 40, alignItems: 'center' },
  header: { alignItems: 'center', marginBottom: 30 },
  logoRow: { flexDirection: 'row', alignItems: 'center', gap: 4 },
  brandFast: { color: '#003B73', fontSize: 28, fontWeight: '900' },
  brandPOS: { color: '#FACC15', fontSize: 28, fontWeight: '900' },
  tagline: { color: '#64748B', fontSize: 12, fontWeight: '700', letterSpacing: 1.5, marginTop: 2, textTransform: 'uppercase' },
  form: { width: '100%' },
  title: { fontSize: 24, fontWeight: '800', color: '#1E293B', marginBottom: 6 },
  subtitle: { fontSize: 14, color: '#64748B', marginBottom: 30 },
  inputGroup: { marginBottom: 16 },
  label: { fontSize: 13, fontWeight: '700', color: '#475569', marginBottom: 6, marginLeft: 4 },
  input: { 
    backgroundColor: '#F8FAFC', borderRadius: 12, height: 56, 
    paddingHorizontal: 16, fontSize: 15, borderWidth: 1, borderColor: '#E2E8F0',
    color: '#1E293B'
  },
  regBtn: { 
    backgroundColor: '#003B73', height: 60, borderRadius: 12, 
    justifyContent: 'center', alignItems: 'center', marginTop: 10
  },
  regBtnText: { color: '#FFFFFF', fontSize: 17, fontWeight: '800', letterSpacing: 0.5 },
  errorText: { color: '#EF4444', textAlign: 'center', marginBottom: 16, fontWeight: '600' },
  footer: { flexDirection: 'row', justifyContent: 'center', marginTop: 24 },
  footerText: { color: '#64748B', fontSize: 14 },
  loginLink: { color: '#003B73', fontSize: 14, fontWeight: '800' },
  
  // Success Screen Styles
  successContent: { flex: 1, justifyContent: 'center', alignItems: 'center', padding: 30 },
  successIconBadge: { 
    width: 100, height: 100, backgroundColor: '#ECFDF5', 
    borderRadius: 50, justifyContent: 'center', alignItems: 'center', marginBottom: 24 
  },
  successTitle: { fontSize: 32, fontWeight: '900', color: '#059669', marginBottom: 12 },
  successSubtitle: { fontSize: 16, color: '#64748B', textAlign: 'center', lineHeight: 24, marginBottom: 40 },
  successButton: { 
    backgroundColor: '#003B73', width: '100%', height: 60, 
    borderRadius: 16, justifyContent: 'center', alignItems: 'center',
    shadowColor: '#003B73', shadowOffset: { width: 0, height: 4 }, shadowOpacity: 0.2, shadowRadius: 8
  },
  successButtonText: { color: '#FFFFFF', fontSize: 18, fontWeight: '800', letterSpacing: 1 }
});

export default RegisterScreen;
