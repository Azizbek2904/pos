import { AppRegistry } from 'react-native';
import App from './App';

// Register the app
AppRegistry.registerComponent('main', () => App);

// Render for web
AppRegistry.runApplication('main', {
  initialProps: {},
  rootTag: document.getElementById('root'),
});
