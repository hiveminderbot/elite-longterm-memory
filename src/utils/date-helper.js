/** @module utils/date-helper */

/**
 * Get today's date in YYYY-MM-DD format
 * @returns {string} Today's date
 */
function getToday() {
  return new Date().toISOString().split('T')[0];
}

/**
 * Format a date for display
 * @param {Date} date - Date to format
 * @returns {string} Formatted date string
 */
function formatDate(date) {
  return date.toLocaleString();
}

/**
 * Format file size for display
 * @param {number} bytes - Size in bytes
 * @returns {string} Formatted size (e.g., "1.5KB")
 */
function formatFileSize(bytes) {
  return `${(bytes / 1024).toFixed(1)}KB`;
}

module.exports = {
  getToday,
  formatDate,
  formatFileSize
};
