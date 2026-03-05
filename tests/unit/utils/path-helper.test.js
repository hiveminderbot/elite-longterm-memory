/** @module tests/unit/utils/path-helper */

const { describe, it } = require('node:test');
const assert = require('node:assert');
const path = require('path');
const { getHomeDir, getLanceDbPath, getMemoryDir, getTodayLogPath } = require('../../../src/utils/path-helper');

describe('path-helper', () => {
  describe('getHomeDir', () => {
    it('should return home directory', () => {
      const home = getHomeDir();
      assert.ok(typeof home === 'string');
      assert.ok(home.length > 0);
    });
  });

  describe('getLanceDbPath', () => {
    it('should return LanceDB path', () => {
      const lancePath = getLanceDbPath();
      assert.ok(lancePath.includes('.clawdbot'));
      assert.ok(lancePath.includes('lancedb'));
    });
  });

  describe('getMemoryDir', () => {
    it('should return memory directory', () => {
      assert.strictEqual(getMemoryDir(), 'memory');
    });
  });

  describe('getTodayLogPath', () => {
    it('should return log path for date', () => {
      const logPath = getTodayLogPath('2026-03-05');
      assert.ok(logPath.includes('memory'));
      assert.ok(logPath.includes('2026-03-05'));
      assert.ok(logPath.endsWith('.md'));
    });
  });
});
