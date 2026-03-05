#!/usr/bin/env node

const { run } = require('../src/cli');

const result = run(process.argv.slice(2));

if (result.output) {
  console.log(result.output);
}

if (!result.success) {
  if (result.help) {
    console.log('\n' + result.help);
  }
  process.exit(1);
}
