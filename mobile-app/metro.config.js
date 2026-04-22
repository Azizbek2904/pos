const { getDefaultConfig } = require('@expo/metro-config');

const config = getDefaultConfig(__dirname);

// Fix for Windows "node:sea" invalid directory error
// This prevents Metro from trying to create shims for certain Node.js built-ins
// that cause path issues on Windows.
config.resolver.unstable_enablePackageExports = false;
config.resolver.unstable_conditionNames = ['browser', 'require', 'import'];

module.exports = config;
