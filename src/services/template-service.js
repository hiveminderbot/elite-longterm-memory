/** @module templates */

const { getSessionStateTemplate } = require('../templates/session-state');
const { getMemoryMdTemplate } = require('../templates/memory-md');
const { getDailyTemplate } = require('../templates/daily-template');

/**
 * Template manager for memory system files
 */
class TemplateService {
  constructor() {
    this.templates = {
      'session-state': getSessionStateTemplate,
      'memory-md': getMemoryMdTemplate,
      'daily-template': getDailyTemplate
    };
  }

  /**
   * Get a template by name
   * @param {string} name - Template name
   * @param {...any} args - Arguments to pass to template function
   * @returns {string|null} Template content or null if not found
   */
  get(name, ...args) {
    const templateFn = this.templates[name];
    if (!templateFn) {
      return null;
    }
    return templateFn(...args);
  }

  /**
   * Check if a template exists
   * @param {string} name - Template name
   * @returns {boolean} True if template exists
   */
  has(name) {
    return name in this.templates;
  }

  /**
   * List all available templates
   * @returns {string[]} Array of template names
   */
  list() {
    return Object.keys(this.templates);
  }
}

module.exports = { TemplateService };
