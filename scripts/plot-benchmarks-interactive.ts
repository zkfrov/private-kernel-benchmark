#!/usr/bin/env tsx

import { spawn, execSync } from 'child_process';
import path from 'path';
import fs from 'fs';
import { fileURLToPath } from 'url';

// Get __dirname equivalent in ES modules
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

/**
 * Check if Python is available
 */
function checkPython(): string {
  try {
    execSync('python3 --version', { stdio: 'pipe' });
    return 'python3';
  } catch (error) {
    try {
      execSync('python --version', { stdio: 'pipe' });
      return 'python';
    } catch (error) {
      throw new Error('Python is not installed or not in PATH');
    }
  }
}

/**
 * Install Python dependencies if needed
 */
function installDependencies(): boolean {
  const requirementsPath = path.join(__dirname, 'requirements.txt');
  const pythonScript = path.join(__dirname, 'plot_benchmarks_interactive.py');
  
  if (!fs.existsSync(requirementsPath)) {
    console.error('requirements.txt not found');
    return false;
  }
  
  if (!fs.existsSync(pythonScript)) {
    console.error('plot_benchmarks_interactive.py not found');
    return false;
  }
  
  console.log('Installing Python dependencies (including Plotly for interactive charts)...');
  try {
    execSync(`pip install -r "${requirementsPath}"`, { 
      stdio: 'inherit',
      cwd: __dirname 
    });
    return true;
  } catch (error) {
    console.error('Failed to install dependencies:', error instanceof Error ? error.message : String(error));
    return false;
  }
}

/**
 * Run the interactive Python plotting script
 */
function runInteractivePlotScript(): void {
  const pythonCmd = checkPython();
  const scriptPath = path.join(__dirname, 'plot_benchmarks_interactive.py');
  
  console.log('🚀 Creating interactive benchmark plots...');
  
  const pythonProcess = spawn(pythonCmd, [scriptPath], {
    stdio: 'inherit',
    cwd: __dirname
  });
  
  pythonProcess.on('close', (code) => {
    if (code === 0) {
      console.log('✅ Interactive plot generation completed successfully!');
      console.log('📊 Check the plots/ directory for the interactive HTML files.');
      console.log('🌐 The main interactive plot should have opened in your browser!');
    } else {
      console.error(`❌ Script failed with exit code ${code}`);
      process.exit(code || 1);
    }
  });
  
  pythonProcess.on('error', (error) => {
    console.error('❌ Failed to run Python script:', error.message);
    process.exit(1);
  });
}

/**
 * Main function
 */
function main(): void {
  console.log('🎨 Starting interactive benchmark plotting...');
  
  try {
    // Check if Python is available
    const pythonCmd = checkPython();
    console.log(`✅ Found Python: ${pythonCmd}`);
    
    // Install dependencies
    if (!installDependencies()) {
      console.error('❌ Failed to install dependencies');
      process.exit(1);
    }
    
    // Run the interactive plotting script
    runInteractivePlotScript();
    
  } catch (error) {
    console.error('❌ Error:', error instanceof Error ? error.message : String(error));
    process.exit(1);
  }
}

// Run if called directly
if (import.meta.url === `file://${process.argv[1]}`) {
  main();
}

export { main, checkPython, installDependencies, runInteractivePlotScript };
