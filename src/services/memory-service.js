/** @module services/memory-service */

const path = require('path');

/**
 * Service for memory system operations
 */
class MemoryService {
  /**
   * @param {FileService} fileService - File service instance
   * @param {TemplateService} templateService - Template service instance
   */
  constructor(fileService, templateService) {
    this.fileService = fileService;
    this.templateService = templateService;
  }

  /**
   * Initialize the memory system in the current directory
   * @returns {Object} Result with created files and status
   */
  initialize() {
    const results = {
      created: [],
      existing: [],
      errors: []
    };

    // Create SESSION-STATE.md
    if (!this.fileService.exists('SESSION-STATE.md')) {
      const content = this.templateService.get('session-state');
      this.fileService.write('SESSION-STATE.md', content);
      results.created.push('SESSION-STATE.md');
    } else {
      results.existing.push('SESSION-STATE.md');
    }

    // Create MEMORY.md
    if (!this.fileService.exists('MEMORY.md')) {
      const content = this.templateService.get('memory-md');
      this.fileService.write('MEMORY.md', content);
      results.created.push('MEMORY.md');
    } else {
      results.existing.push('MEMORY.md');
    }

    // Create memory directory
    if (!this.fileService.exists('memory')) {
      this.fileService.mkdir('memory');
      results.created.push('memory/');
    } else {
      results.existing.push('memory/');
    }

    // Create today's log
    const today = new Date().toISOString().split('T')[0];
    const todayFile = `memory/${today}.md`;
    if (!this.fileService.exists(todayFile)) {
      const content = this.templateService.get('daily-template', today);
      this.fileService.write(todayFile, content);
      results.created.push(todayFile);
    }

    return results;
  }

  /**
   * Create today's daily log file
   * @returns {Object} Result with file path and status
   */
  createTodayLog() {
    const today = new Date().toISOString().split('T')[0];
    const todayFile = `memory/${today}.md`;

    // Ensure memory directory exists
    this.fileService.mkdir('memory');

    if (!this.fileService.exists(todayFile)) {
      const content = this.templateService.get('daily-template', today);
      this.fileService.write(todayFile, content);
      return { created: true, path: todayFile };
    }

    return { created: false, path: todayFile };
  }

  /**
   * Get the status of the memory system
   * @returns {Object} Status information
   */
  getStatus() {
    const status = {
      files: {},
      lancedb: false
    };

    // Check SESSION-STATE.md
    if (this.fileService.exists('SESSION-STATE.md')) {
      const stat = this.fileService.stat('SESSION-STATE.md');
      status.files.sessionState = {
        exists: true,
        size: stat.size,
        modified: stat.mtime
      };
    } else {
      status.files.sessionState = { exists: false };
    }

    // Check MEMORY.md
    if (this.fileService.exists('MEMORY.md')) {
      const stat = this.fileService.stat('MEMORY.md');
      const lines = this.fileService.read('MEMORY.md').split('\n').length;
      status.files.memoryMd = {
        exists: true,
        size: stat.size,
        lines: lines,
        modified: stat.mtime
      };
    } else {
      status.files.memoryMd = { exists: false };
    }

    // Check memory directory
    if (this.fileService.exists('memory')) {
      const files = this.fileService.readdir('memory').filter(f => f.endsWith('.md'));
      status.files.memoryDir = {
        exists: true,
        logCount: files.length
      };
    } else {
      status.files.memoryDir = { exists: false, logCount: 0 };
    }

    // Check LanceDB
    const lancedbPath = path.join(this.fileService.getHomeDir(), '.clawdbot/memory/lancedb');
    status.lancedb = this.fileService.exists(lancedbPath);

    return status;
  }
}

module.exports = { MemoryService };
