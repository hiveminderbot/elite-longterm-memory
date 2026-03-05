/** @module tests/unit/commands/init */

const { describe, it, before, after } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { initCommand } = require('../../../src/commands/init');

describe('initCommand', () => {
  let tempDir;
  let originalCwd;

  before(() => {
    originalCwd = process.cwd();
    tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'elite-init-test-'));
    process.chdir(tempDir);
  });

  after(() => {
    process.chdir(originalCwd);
    if (fs.existsSync(tempDir)) {
      fs.rmSync(tempDir, { recursive: true });
    }
  });

  it('should initialize memory system', () => {
    const result = initCommand();
    
    assert.strictEqual(result.success, true);
    assert.ok(result.output.includes('Initializing'));
    assert.ok(result.output.includes('SESSION-STATE.md'));
    assert.ok(result.output.includes('MEMORY.md'));
    assert.ok(result.results.created.length > 0);
  });

  it('should create SESSION-STATE.md', () => {
    assert.strictEqual(fs.existsSync(path.join(tempDir, 'SESSION-STATE.md')), true);
  });

  it('should create MEMORY.md', () => {
    assert.strictEqual(fs.existsSync(path.join(tempDir, 'MEMORY.md')), true);
  });

  it('should create memory directory', () => {
    assert.strictEqual(fs.existsSync(path.join(tempDir, 'memory')), true);
  });
});
