/** @module tests/unit/services/memory-service */

const { describe, it, before, after } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { FileService } = require('../../../src/services/file-service');
const { TemplateService } = require('../../../src/services/template-service');
const { MemoryService } = require('../../../src/services/memory-service');

describe('MemoryService', () => {
  let service;
  let fileService;
  let templateService;
  let tempDir;
  let originalCwd;

  before(() => {
    originalCwd = process.cwd();
    tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'elite-mem-test-'));
    process.chdir(tempDir);
    
    fileService = new FileService();
    templateService = new TemplateService();
    service = new MemoryService(fileService, templateService);
  });

  after(() => {
    process.chdir(originalCwd);
    if (fs.existsSync(tempDir)) {
      fs.rmSync(tempDir, { recursive: true });
    }
  });

  describe('initialize', () => {
    it('should create all memory files', () => {
      const results = service.initialize();
      
      assert.ok(results.created.includes('SESSION-STATE.md'));
      assert.ok(results.created.includes('MEMORY.md'));
      assert.ok(results.created.includes('memory/'));
      
      assert.strictEqual(fs.existsSync(path.join(tempDir, 'SESSION-STATE.md')), true);
      assert.strictEqual(fs.existsSync(path.join(tempDir, 'MEMORY.md')), true);
      assert.strictEqual(fs.existsSync(path.join(tempDir, 'memory')), true);
    });

    it('should track existing files', () => {
      // Run again - files should now exist
      const results = service.initialize();
      
      assert.ok(results.existing.includes('SESSION-STATE.md'));
      assert.ok(results.existing.includes('MEMORY.md'));
      assert.ok(results.existing.includes('memory/'));
    });
  });

  describe('createTodayLog', () => {
    it('should return path to today log file', () => {
      const result = service.createTodayLog();
      
      // File may already exist from initialize()
      assert.ok(result.path.includes('.md'));
      assert.ok(fs.existsSync(path.join(tempDir, result.path)));
    });

    it('should not recreate existing log', () => {
      // First call ensures file exists
      service.createTodayLog();
      // Second call should report not created
      const result = service.createTodayLog();
      
      assert.strictEqual(result.created, false);
      assert.ok(result.path.includes('.md'));
    });
  });

  describe('getStatus', () => {
    it('should return status with all files', () => {
      const status = service.getStatus();
      
      assert.ok(status.files);
      assert.ok(status.files.sessionState);
      assert.ok(status.files.memoryMd);
      assert.ok(status.files.memoryDir);
      assert.strictEqual(typeof status.lancedb, 'boolean');
    });

    it('should report existing files correctly', () => {
      const status = service.getStatus();
      
      assert.strictEqual(status.files.sessionState.exists, true);
      assert.strictEqual(status.files.memoryMd.exists, true);
      assert.strictEqual(status.files.memoryDir.exists, true);
      assert.ok(status.files.memoryMd.lines > 0);
    });
  });
});
