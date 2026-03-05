/** @module commands/today */

const { FileService } = require('../services/file-service');
const { TemplateService } = require('../services/template-service');
const { MemoryService } = require('../services/memory-service');

/**
 * Today command - creates today's daily log
 * @returns {Object} Command result
 */
function todayCommand() {
  const fileService = new FileService();
  const templateService = new TemplateService();
  const memoryService = new MemoryService(fileService, templateService);

  const result = memoryService.createTodayLog();

  if (result.created) {
    return {
      success: true,
      output: `✓ Created ${result.path}`,
      path: result.path
    };
  } else {
    return {
      success: true,
      output: `• ${result.path} already exists`,
      path: result.path
    };
  }
}

module.exports = { todayCommand };
