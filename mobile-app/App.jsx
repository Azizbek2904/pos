import React from 'react';
import { View, Text, StyleSheet, ActivityIndicator, StatusBar } from 'react-native';
import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { createStackNavigator } from '@react-navigation/stack';
import { AuthProvider, useAuth } from './src/context/AuthContext';

// Screens
import LoginScreen from './src/screens/LoginScreen';
import RegisterScreen from './src/screens/RegisterScreen';
import POSScreen from './src/screens/POSScreen';
import FinanceScreen from './src/screens/FinanceScreen';
import InventoryScreen from './src/screens/InventoryScreen';
import CustomerScreen from './src/screens/CustomerScreen';
import SuperAdminScreen from './src/screens/SuperAdminScreen';

const Tab = createBottomTabNavigator();
const Stack = createStackNavigator();

const AuthStack = () => (
  <Stack.Navigator screenOptions={{ headerShown: false }}>
    <Stack.Screen name="Login" component={LoginScreen} />
    <Stack.Screen name="Register" component={RegisterScreen} />
  </Stack.Navigator>
);

const MainNavigator = () => {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <View style={{ flex: 1, backgroundColor: '#FFFFFF', justifyContent: 'center', alignItems: 'center' }}>
        <ActivityIndicator size="large" color="#003B73" />
      </View>
    );
  }

  // If not logged in, show the Auth stack
  if (!user) {
    return <AuthStack />;
  }

  // Role-based Navigation
  const isSuperAdmin = user?.role === 'SUPER_ADMIN';

  if (isSuperAdmin) {
    return (
      <Tab.Navigator screenOptions={{ headerShown: false, tabBarStyle: styles.tabBar }}>
        <Tab.Screen name="Tenants" component={SuperAdminScreen} options={{ tabBarIcon: () => <Text>🏢</Text> }} />
        <Tab.Screen name="Global Stats" component={FinanceScreen} options={{ tabBarIcon: () => <Text>🌍</Text> }} />
      </Tab.Navigator>
    );
  }

  return (
    <Tab.Navigator screenOptions={{ 
      headerShown: false, 
      tabBarStyle: styles.tabBar,
      tabBarActiveTintColor: '#003B73',
      tabBarInactiveTintColor: '#94A3B8'
    }}>
      <Tab.Screen name="POS" component={POSScreen} options={{ tabBarIcon: () => <Text>🛒</Text> }} />
      <Tab.Screen name="Finance" component={FinanceScreen} options={{ tabBarIcon: () => <Text>💰</Text> }} />
      <Tab.Screen name="Stock" component={InventoryScreen} options={{ tabBarIcon: () => <Text>📦</Text> }} />
      <Tab.Screen name="CRM" component={CustomerScreen} options={{ tabBarIcon: () => <Text>👥</Text> }} />
    </Tab.Navigator>
  );
};

export default function App() {
  return (
    <AuthProvider>
      <View style={{ flex: 1, backgroundColor: '#FFFFFF' }}>
        <StatusBar barStyle="dark-content" backgroundColor="#FFFFFF" />
        <NavigationContainer>
          <MainNavigator />
        </NavigationContainer>
      </View>
    </AuthProvider>
  );
}

const styles = StyleSheet.create({
  tabBar: {
    backgroundColor: '#FFFFFF',
    borderTopWidth: 1,
    borderTopColor: '#F1F5F9',
    height: 70,
    paddingBottom: 10,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: -4 },
    shadowOpacity: 0.05,
    shadowRadius: 10,
    elevation: 10
  }
});
