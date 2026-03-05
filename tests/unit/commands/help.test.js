/** @module tests/unit/commands/help */

const { describe, it } = require('node:test');
const assert = require('node:assert');
const { helpCommand } = require('../../../src/commands/help');

describe('helpCommand', () => {
  it('should return help text', () => {
    const result = helpCommand();
    
    assert.strictEqual(result.success, true);
    assert.ok(result.output);
    assert.ok(result.output.includes('Elite Longterm Memory CLI'));
    assert.ok(result.output.includes('init'));
    assert.ok(result.output.includes('today'));
    assert.ok(result.output.includes('status'));
    assert.ok(result.output.includes('help'));
  });
});
