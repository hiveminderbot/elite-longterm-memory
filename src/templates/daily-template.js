/** @module templates/daily-template */

/**
 * Get the daily log template content for a specific date
 * @param {string} date - Date string (YYYY-MM-DD)
 * @returns {string} Template content
 */
function getDailyTemplate(date) {
  return `# ${date} — Daily Log

## Tasks Completed
- 

## Decisions Made
- 

## Lessons Learned
- 

## Tomorrow
- 
`;
}

module.exports = { getDailyTemplate };
