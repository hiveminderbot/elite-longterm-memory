/** @module tests/unit/commands/status */

const { describe, it, before, after } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { statusCommand } = require('../../../src/commands/status');
const { initCommand } = require('../../../src/commands/init');

describe('statusCommand', () => {
  let tempDir;
  let originalCwd;

  before(() => {
    originalCwd = process.cwd();
    tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'elite-status-test-'));
    process.chdir(tempDir);
  });

  after(() => {
    process.chdir(originalCwd);
    if (fs.existsSync(tempDir)) {
      fs.rmSync(tempDir, { recursive: true });
    }
  });

  it('should return status for uninitialized directory', () => {
    const result = statusCommand();
    
    assert.strictEqual(result.success, true);
    assert.ok(result.output.includes('SESSION-STATE.md'));
    assert.ok(result.output.includes('MEMORY.md'));
    assert.ok(result.status);
  });

  it('should show missing files for uninitialized directory', () => {
    const result = statusCommand();
    
    assert.strictEqual(result.status.files.sessionState.exists, false);
    assert.strictEqual(result.status.files.memoryMd.exists, false);
  });

  it('should show existing files after init', () => {
    initCommand();
    const result = statusCommand();
    
    assert.strictEqual(result.status.files.sessionState.exists, true);
    assert.strictEqual(result.status.files.memoryMd.exists, true);
    assert.ok(result.output.includes('✓'));
  });
});
