/** @module index */

const { run, commands } = require('./cli');
const { TemplateService } = require('./services/template-service');
const { FileService } = require('./services/file-service');
const { MemoryService } = require('./services/memory-service');
const { initCommand } = require('./commands/init');
const { todayCommand } = require('./commands/today');
const { statusCommand } = require('./commands/status');
const { helpCommand } = require('./commands/help');
const { getToday, formatDate, formatFileSize } = require('./utils/date-helper');
const { getHomeDir, getLanceDbPath, getMemoryDir, getTodayLogPath } = require('./utils/path-helper');

module.exports = {
  // CLI
  run,
  commands,
  
  // Services
  TemplateService,
  FileService,
  MemoryService,
  
  // Commands
  initCommand,
  todayCommand,
  statusCommand,
  helpCommand,
  
  // Utils
  getToday,
  formatDate,
  formatFileSize,
  getHomeDir,
  getLanceDbPath,
  getMemoryDir,
  getTodayLogPath
};
