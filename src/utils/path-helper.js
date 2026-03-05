/** @module utils/path-helper */

const path = require('path');

/**
 * Get the user's home directory
 * @returns {string} Home directory path
 */
function getHomeDir() {
  return process.env.HOME || process.env.USERPROFILE || '/tmp';
}

/**
 * Get the LanceDB path
 * @returns {string} LanceDB directory path
 */
function getLanceDbPath() {
  return path.join(getHomeDir(), '.clawdbot/memory/lancedb');
}

/**
 * Get the memory directory path (relative to cwd)
 * @returns {string} Memory directory path
 */
function getMemoryDir() {
  return 'memory';
}

/**
 * Get the path for today's log file
 * @param {string} date - Date string (YYYY-MM-DD)
 * @returns {string} Log file path
 */
function getTodayLogPath(date) {
  return path.join('memory', `${date}.md`);
}

module.exports = {
  getHomeDir,
  getLanceDbPath,
  getMemoryDir,
  getTodayLogPath
};
