/** @module tests/unit/commands/today */

const { describe, it, before, after } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { todayCommand } = require('../../../src/commands/today');

describe('todayCommand', () => {
  let tempDir;
  let originalCwd;

  before(() => {
    originalCwd = process.cwd();
    tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'elite-today-test-'));
    process.chdir(tempDir);
  });

  after(() => {
    process.chdir(originalCwd);
    if (fs.existsSync(tempDir)) {
      fs.rmSync(tempDir, { recursive: true });
    }
  });

  it('should create today log file', () => {
    const result = todayCommand();
    
    assert.strictEqual(result.success, true);
    assert.ok(result.output.includes('Created'));
    assert.ok(result.path);
    assert.ok(fs.existsSync(path.join(tempDir, result.path)));
  });

  it('should report existing log file', () => {
    const result = todayCommand();
    
    assert.strictEqual(result.success, true);
    assert.ok(result.output.includes('already exists'));
    assert.ok(result.path);
  });
});
