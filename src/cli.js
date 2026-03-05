/** @module cli */

const { initCommand } = require('./commands/init');
const { todayCommand } = require('./commands/today');
const { statusCommand } = require('./commands/status');
const { helpCommand } = require('./commands/help');

/**
 * Available commands
 */
const commands = {
  init: initCommand,
  today: todayCommand,
  status: statusCommand,
  help: helpCommand
};

/**
 * Run the CLI with given arguments
 * @param {string[]} args - Command line arguments
 * @returns {Object} Command result
 */
function run(args) {
  const command = args[0] || 'help';

  if (commands[command]) {
    return commands[command]();
  } else {
    return {
      success: false,
      output: `Unknown command: ${command}`,
      help: helpCommand().output
    };
  }
}

module.exports = { run, commands };
