/** @module tests/unit/services/file-service */

const { describe, it, before, after } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { FileService } = require('../../../src/services/file-service');

describe('FileService', () => {
  let service;
  let tempDir;

  before(() => {
    service = new FileService();
    tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'elite-test-'));
  });

  after(() => {
    if (fs.existsSync(tempDir)) {
      fs.rmSync(tempDir, { recursive: true });
    }
  });

  describe('exists', () => {
    it('should return true for existing file', () => {
      const testFile = path.join(tempDir, 'test.txt');
      fs.writeFileSync(testFile, 'test');
      assert.strictEqual(service.exists(testFile), true);
    });

    it('should return false for non-existing file', () => {
      const testFile = path.join(tempDir, 'nonexistent.txt');
      assert.strictEqual(service.exists(testFile), false);
    });
  });

  describe('write and read', () => {
    it('should write and read file content', () => {
      const testFile = path.join(tempDir, 'write-test.txt');
      const content = 'Hello, World!';
      
      service.write(testFile, content);
      const read = service.read(testFile);
      
      assert.strictEqual(read, content);
    });
  });

  describe('mkdir', () => {
    it('should create directory', () => {
      const testDir = path.join(tempDir, 'new-dir');
      service.mkdir(testDir);
      assert.strictEqual(fs.existsSync(testDir), true);
      assert.strictEqual(fs.statSync(testDir).isDirectory(), true);
    });

    it('should not fail if directory exists', () => {
      const testDir = path.join(tempDir, 'existing-dir');
      fs.mkdirSync(testDir);
      
      // Should not throw
      service.mkdir(testDir);
      assert.strictEqual(fs.existsSync(testDir), true);
    });
  });

  describe('stat', () => {
    it('should return file stats', () => {
      const testFile = path.join(tempDir, 'stat-test.txt');
      fs.writeFileSync(testFile, 'test content');
      
      const stats = service.stat(testFile);
      assert.ok(stats);
      assert.ok(stats.size > 0);
      assert.ok(stats.mtime);
    });
  });

  describe('readdir', () => {
    it('should return directory contents', () => {
      const testDir = path.join(tempDir, 'read-dir');
      fs.mkdirSync(testDir);
      fs.writeFileSync(path.join(testDir, 'file1.txt'), '1');
      fs.writeFileSync(path.join(testDir, 'file2.txt'), '2');
      
      const files = service.readdir(testDir);
      assert.ok(files.includes('file1.txt'));
      assert.ok(files.includes('file2.txt'));
    });

    it('should return empty array for non-existing directory', () => {
      const files = service.readdir(path.join(tempDir, 'nonexistent'));
      assert.deepStrictEqual(files, []);
    });
  });

  describe('getHomeDir', () => {
    it('should return home directory', () => {
      const home = service.getHomeDir();
      assert.ok(home);
      assert.ok(typeof home === 'string');
      assert.ok(home.length > 0);
    });
  });
});
