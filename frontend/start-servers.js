#!/usr/bin/env node

const { spawn } = require('child_process');
const { resolve } = require('path');

console.log('Starting backend and frontend for integration tests...');

// Start backend
const backend = spawn('cd ../backend && source venv/bin/activate && python -m uvicorn main:app --reload --port 8000', {
  shell: true,
  stdio: 'inherit'
});

backend.on('error', (err) => {
  console.error('Failed to start backend:', err);
  process.exit(1);
});

// Wait a moment for backend to start
setTimeout(() => {
  // Start frontend
  const frontend = spawn('npx next dev -p 3000', {
    cwd: __dirname,
    shell: true,
    stdio: 'inherit'
  });

  frontend.on('error', (err) => {
    console.error('Failed to start frontend:', err);
    backend.kill();
    process.exit(1);
  });

  // Handle termination
  process.on('SIGINT', () => {
    console.log('\nShutting down servers...');
    backend.kill();
    frontend.kill();
    process.exit(0);
  });
}, 2000);