/** @module services/file-service */

const fs = require('fs');
const path = require('path');

/**
 * Service for file system operations
 */
class FileService {
  /**
   * Check if a file exists
   * @param {string} filePath - Path to check
   * @returns {boolean} True if file exists
   */
  exists(filePath) {
    return fs.existsSync(filePath);
  }

  /**
   * Write content to a file
   * @param {string} filePath - Path to write
   * @param {string} content - Content to write
   */
  write(filePath, content) {
    fs.writeFileSync(filePath, content);
  }

  /**
   * Read content from a file
   * @param {string} filePath - Path to read
   * @returns {string} File content
   */
  read(filePath) {
    return fs.readFileSync(filePath, 'utf8');
  }

  /**
   * Create a directory if it doesn't exist
   * @param {string} dirPath - Directory path
   */
  mkdir(dirPath) {
    if (!fs.existsSync(dirPath)) {
      fs.mkdirSync(dirPath, { recursive: true });
    }
  }

  /**
   * Get file statistics
   * @param {string} filePath - Path to stat
   * @returns {fs.Stats} File stats
   */
  stat(filePath) {
    return fs.statSync(filePath);
  }

  /**
   * Read directory contents
   * @param {string} dirPath - Directory to read
   * @returns {string[]} Array of filenames
   */
  readdir(dirPath) {
    if (!fs.existsSync(dirPath)) {
      return [];
    }
    return fs.readdirSync(dirPath);
  }

  /**
   * Get the user's home directory
   * @returns {string} Home directory path
   */
  getHomeDir() {
    return process.env.HOME || process.env.USERPROFILE || '/tmp';
  }
}

module.exports = { FileService };
