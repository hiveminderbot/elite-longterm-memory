/** @module commands/init */

const { FileService } = require('../services/file-service');
const { TemplateService } = require('../services/template-service');
const { MemoryService } = require('../services/memory-service');

/**
 * Initialize command - sets up the memory system
 * @returns {Object} Command result
 */
function initCommand() {
  const fileService = new FileService();
  const templateService = new TemplateService();
  const memoryService = new MemoryService(fileService, templateService);

  const results = memoryService.initialize();

  // Format output
  const output = [];
  output.push('🧠 Initializing Elite Longterm Memory...\n');

  for (const file of results.created) {
    output.push(`✓ Created ${file}`);
  }

  for (const file of results.existing) {
    output.push(`• ${file} already exists`);
  }

  output.push('\n🎉 Elite Longterm Memory initialized!');
  output.push('\nNext steps:');
  output.push('1. Add SESSION-STATE.md to your agent context');
  output.push('2. Configure LanceDB plugin in clawdbot.json');
  output.push('3. Review SKILL.md for full setup guide');

  return {
    success: true,
    output: output.join('\n'),
    results
  };
}

module.exports = { initCommand };
