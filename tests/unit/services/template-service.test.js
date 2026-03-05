/** @module tests/unit/services/template-service */

const { describe, it } = require('node:test');
const assert = require('node:assert');
const { TemplateService } = require('../../../src/services/template-service');

describe('TemplateService', () => {
  describe('constructor', () => {
    it('should create a template service instance', () => {
      const service = new TemplateService();
      assert.ok(service);
    });
  });

  describe('get', () => {
    it('should return session-state template', () => {
      const service = new TemplateService();
      const template = service.get('session-state');
      assert.ok(template);
      assert.ok(template.includes('SESSION-STATE.md'));
      assert.ok(template.includes('Current Task'));
    });

    it('should return memory-md template', () => {
      const service = new TemplateService();
      const template = service.get('memory-md');
      assert.ok(template);
      assert.ok(template.includes('MEMORY.md'));
      assert.ok(template.includes('About the User'));
    });

    it('should return daily-template with date', () => {
      const service = new TemplateService();
      const template = service.get('daily-template', '2026-03-05');
      assert.ok(template);
      assert.ok(template.includes('2026-03-05'));
      assert.ok(template.includes('Daily Log'));
    });

    it('should return null for unknown template', () => {
      const service = new TemplateService();
      const template = service.get('unknown');
      assert.strictEqual(template, null);
    });
  });

  describe('has', () => {
    it('should return true for existing template', () => {
      const service = new TemplateService();
      assert.strictEqual(service.has('session-state'), true);
      assert.strictEqual(service.has('memory-md'), true);
      assert.strictEqual(service.has('daily-template'), true);
    });

    it('should return false for non-existing template', () => {
      const service = new TemplateService();
      assert.strictEqual(service.has('unknown'), false);
    });
  });

  describe('list', () => {
    it('should return all template names', () => {
      const service = new TemplateService();
      const templates = service.list();
      assert.ok(Array.isArray(templates));
      assert.ok(templates.includes('session-state'));
      assert.ok(templates.includes('memory-md'));
      assert.ok(templates.includes('daily-template'));
    });
  });
});
