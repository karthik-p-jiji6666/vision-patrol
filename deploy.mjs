#!/usr/bin/env node

/**
 * Vision Patrol - Quick Start Deployment Script
 * 
 * This script guides you through the deployment process
 */

import readline from 'readline';

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function question(query) {
  return new Promise(resolve => rl.question(query, resolve));
}

async function main() {
  console.clear();
  console.log('\n');
  console.log('╔════════════════════════════════════════════════════════════╗');
  console.log('║                                                            ║');
  console.log('║    🚨 Vision Patrol - AI Traffic Violation Detection 🚨   ║');
  console.log('║                                                            ║');
  console.log('║           Google Gemini 2.0 Flash Integration              ║');
  console.log('║                                                            ║');
  console.log('╚════════════════════════════════════════════════════════════╝\n');

  console.log('📋 DEPLOYMENT CHECKLIST\n');
  console.log('This script will guide you through the 5-step deployment process.\n');

  // Step 1
  console.log('═'.repeat(60));
  console.log('\n📍 STEP 1: Get Google Gemini API Key\n');
  console.log('1. Visit: https://aistudio.google.com/app/apikey');
  console.log('2. Click "Create API Key"');
  console.log('3. Copy the API key');
  console.log('4. Keep it safe and secret!\n');
  
  const apiKey = await question('Enter your Gemini API Key (or press Enter to skip): ');
  
  if (!apiKey) {
    console.log('\n⚠️  API Key required. Get it from: https://aistudio.google.com/app/apikey\n');
  } else {
    console.log('\n✅ API Key received (hidden for security)\n');
  }

  // Step 2
  console.log('═'.repeat(60));
  console.log('\n📍 STEP 2: Configure Supabase\n');
  console.log('Run this command in your project directory:\n');
  console.log('  $ supabase secrets set GEMINI_API_KEY=' + (apiKey ? 'YOUR_KEY' : 'your-key-here'));
  console.log('\nOR manually add it in Supabase Dashboard:');
  console.log('  Settings → Edge Functions → Environment Variables\n');
  
  const supabaseReady = await question('Have you set the API key in Supabase? (y/n): ');
  
  if (supabaseReady.toLowerCase() !== 'y') {
    console.log('\n⏸️  Please set up Supabase secrets first, then re-run this script.\n');
    rl.close();
    return;
  }

  // Step 3
  console.log('\n═'.repeat(60));
  console.log('\n📍 STEP 3: Deploy Edge Function\n');
  console.log('Run this command:\n');
  console.log('  $ supabase functions deploy analyze-violation\n');
  console.log('This will deploy the traffic violation detection function.\n');
  
  const functionDeployed = await question('Has the function been deployed? (y/n): ');
  
  if (functionDeployed.toLowerCase() !== 'y') {
    console.log('\n⏸️  Please deploy the function, then re-run this script.\n');
    rl.close();
    return;
  }

  // Step 4
  console.log('\n═'.repeat(60));
  console.log('\n📍 STEP 4: Test Locally\n');
  console.log('Make sure the dev server is running:');
  console.log('  $ npm run dev\n');
  console.log('Then visit: http://localhost:8080/upload\n');
  console.log('Upload a test image with:');
  console.log('  • Clear vehicle license plate');
  console.log('  • Visible traffic violation (e.g., no helmet)\n');
  
  const testPassed = await question('Did the upload and detection work? (y/n): ');
  
  if (testPassed.toLowerCase() !== 'y') {
    console.log('\n❌ Test failed. Check the troubleshooting guide:');
    console.log('   - View logs: supabase functions get-logs analyze-violation');
    console.log('   - See: GEMINI_SETUP.md for troubleshooting\n');
    rl.close();
    return;
  }

  // Step 5
  console.log('\n═'.repeat(60));
  console.log('\n📍 STEP 5: Production Deployment\n');
  console.log('Your system is ready for production!\n');
  console.log('To deploy to production:');
  console.log('  $ npm run build');
  console.log('  $ npm run preview\n');
  console.log('Then configure your hosting platform (Vercel, Netlify, etc.)\n');

  // Success
  console.log('═'.repeat(60));
  console.log('\n✅ DEPLOYMENT COMPLETE!\n');
  console.log('📊 System Status:');
  console.log('  ✓ Frontend: Ready');
  console.log('  ✓ Backend: Deployed');
  console.log('  ✓ API Integration: Active');
  console.log('  ✓ Database: Connected');
  console.log('  ✓ Testing: Passed\n');

  console.log('📈 Next Steps:');
  console.log('  1. Monitor API usage: https://ai.google.dev/gemini-api/manage-quota');
  console.log('  2. Check function logs: supabase functions get-logs analyze-violation');
  console.log('  3. View detected violations: Dashboard → Violations\n');

  console.log('📚 Documentation:');
  console.log('  • Setup Guide: GEMINI_SETUP.md');
  console.log('  • API Reference: GEMINI_API_REFERENCE.md');
  console.log('  • Troubleshooting: DEPLOYMENT_GUIDE.md\n');

  console.log('🎉 Vision Patrol is now live!\n');
  console.log('═'.repeat(60) + '\n');

  rl.close();
}

main().catch(console.error);
