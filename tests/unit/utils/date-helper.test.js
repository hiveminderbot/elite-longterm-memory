/** @module tests/unit/utils/date-helper */

const { describe, it } = require('node:test');
const assert = require('node:assert');
const { getToday, formatDate, formatFileSize } = require('../../../src/utils/date-helper');

describe('date-helper', () => {
  describe('getToday', () => {
    it('should return date in YYYY-MM-DD format', () => {
      const today = getToday();
      assert.ok(/\d{4}-\d{2}-\d{2}/.test(today));
    });
  });

  describe('formatDate', () => {
    it('should format date as string', () => {
      const date = new Date('2026-03-05T12:00:00Z');
      const formatted = formatDate(date);
      assert.ok(typeof formatted === 'string');
      assert.ok(formatted.length > 0);
    });
  });

  describe('formatFileSize', () => {
    it('should format bytes to KB', () => {
      assert.strictEqual(formatFileSize(1024), '1.0KB');
      assert.strictEqual(formatFileSize(1536), '1.5KB');
      assert.strictEqual(formatFileSize(2048), '2.0KB');
    });
  });
});
