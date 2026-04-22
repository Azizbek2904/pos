import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import path from 'path';

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      'react-native': 'react-native-web',
      'expo-linear-gradient': 'react-native-web-linear-gradient',
    },
    extensions: ['.web.js', '.js', '.jsx', '.ts', '.tsx'],
  },
  optimizeDeps: {
    exclude: ['react-native'],
    esbuildOptions: {
      resolveExtensions: ['.web.js', '.js', '.jsx', '.ts', '.tsx', '.json'],
      loader: {
        '.js': 'jsx',
      },
      define: {
        __DEV__: 'true',
      }
    },
  },
  define: {
    global: 'window',
    __DEV__: JSON.stringify(process.env.NODE_ENV !== 'production'),
  },
  server: {
    port: 5173,
  }
});
