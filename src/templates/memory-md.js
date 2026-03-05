/** @module templates/memory-md */

/**
 * Get the MEMORY.md template content
 * @returns {string} Template content
 */
function getMemoryMdTemplate() {
  return `# MEMORY.md — Long-Term Memory

## About the User
[Add user preferences, communication style, etc.]

## Projects
[Active projects and their status]

## Decisions Log
[Important decisions and why they were made]

## Lessons Learned
[Mistakes to avoid, patterns that work]

## Preferences
[Tools, frameworks, workflows the user prefers]

---
*Curated memory — distill insights from daily logs here*
`;
}

module.exports = { getMemoryMdTemplate };
