/** @module tests/integration/cli */

const { describe, it, before, after } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { run, commands } = require('../../src/cli');

describe('CLI Integration', () => {
  let tempDir;
  let originalCwd;

  before(() => {
    originalCwd = process.cwd();
    tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'elite-cli-test-'));
    process.chdir(tempDir);
  });

  after(() => {
    process.chdir(originalCwd);
    if (fs.existsSync(tempDir)) {
      fs.rmSync(tempDir, { recursive: true });
    }
  });

  describe('commands object', () => {
    it('should have all commands', () => {
      assert.ok(commands.init);
      assert.ok(commands.today);
      assert.ok(commands.status);
      assert.ok(commands.help);
    });
  });

  describe('run', () => {
    it('should run init command', () => {
      const result = run(['init']);
      
      assert.strictEqual(result.success, true);
      assert.ok(result.output.includes('Initializing'));
    });

    it('should run status command', () => {
      const result = run(['status']);
      
      assert.strictEqual(result.success, true);
      assert.ok(result.output.includes('Status'));
    });

    it('should run today command', () => {
      const result = run(['today']);
      
      assert.strictEqual(result.success, true);
      assert.ok(result.output.includes('Created') || result.output.includes('already exists'));
    });

    it('should run help command', () => {
      const result = run(['help']);
      
      assert.strictEqual(result.success, true);
      assert.ok(result.output.includes('Elite Longterm Memory CLI'));
    });

    it('should default to help when no command', () => {
      const result = run([]);
      
      assert.strictEqual(result.success, true);
      assert.ok(result.output.includes('Elite Longterm Memory CLI'));
    });

    it('should handle unknown command', () => {
      const result = run(['unknown']);
      
      assert.strictEqual(result.success, false);
      assert.ok(result.output.includes('Unknown command'));
    });
  });
});
