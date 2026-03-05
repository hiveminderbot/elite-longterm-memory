/** @module commands/status */

const { FileService } = require('../services/file-service');
const { TemplateService } = require('../services/template-service');
const { MemoryService } = require('../services/memory-service');
const { formatFileSize, formatDate } = require('../utils/date-helper');

/**
 * Status command - checks memory system health
 * @returns {Object} Command result
 */
function statusCommand() {
  const fileService = new FileService();
  const templateService = new TemplateService();
  const memoryService = new MemoryService(fileService, templateService);

  const status = memoryService.getStatus();

  // Format output
  const output = [];
  output.push('🧠 Elite Longterm Memory Status\n');

  // SESSION-STATE.md
  if (status.files.sessionState.exists) {
    const size = formatFileSize(status.files.sessionState.size);
    const modified = formatDate(status.files.sessionState.modified);
    output.push(`✓ SESSION-STATE.md (${size}, modified ${modified})`);
  } else {
    output.push('✗ SESSION-STATE.md missing');
  }

  // MEMORY.md
  if (status.files.memoryMd.exists) {
    const lines = status.files.memoryMd.lines;
    const size = formatFileSize(status.files.memoryMd.size);
    output.push(`✓ MEMORY.md (${lines} lines, ${size})`);
  } else {
    output.push('✗ MEMORY.md missing');
  }

  // memory directory
  if (status.files.memoryDir.exists) {
    output.push(`✓ memory/ (${status.files.memoryDir.logCount} daily logs)`);
  } else {
    output.push('✗ memory/ directory missing');
  }

  // LanceDB
  if (status.lancedb) {
    output.push('✓ LanceDB vectors initialized');
  } else {
    output.push('• LanceDB not initialized (optional)');
  }

  return {
    success: true,
    output: output.join('\n'),
    status
  };
}

module.exports = { statusCommand };
