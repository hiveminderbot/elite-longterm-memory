/** @module commands/help */

/**
 * Help command - shows CLI help
 * @returns {Object} Command result
 */
function helpCommand() {
  const output = `
🧠 Elite Longterm Memory CLI

Commands:
  init     Initialize memory system in current directory
  today    Create today's daily log file
  status   Check memory system health
  help     Show this help

Usage:
  npx elite-longterm-memory init
  npx elite-longterm-memory status
`;

  return {
    success: true,
    output: output.trim()
  };
}

module.exports = { helpCommand };
