const { initializeDatabase } = require('./database/schema');
const { seedDatabase } = require('./seedData');
const app = require('./app');

initializeDatabase();

setTimeout(() => {
  seedDatabase();
}, 1000);

console.log('Responsible AI LMS Server starting...');