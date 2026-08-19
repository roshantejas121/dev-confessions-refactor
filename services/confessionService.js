const { categories, maxConfessionLength } = require('../config/env')

const confessions = []
let nextConfessionId = 1

function validateConfessionInput(confessionData) {
  if (!confessionData) {
    return { valid: false, response: { status: 400, body: { msg: 'bad' } } }
  }

  if (!confessionData.text) {
    return { valid: false, response: { status: 400, body: { msg: 'need text' } } }
  }

  if (confessionData.text.length >= maxConfessionLength) {
    return {
      valid: false,
      response: {
        status: 400,
        body: { error: `text too big, must be less than ${maxConfessionLength} characters long buddy` }
      }
    }
  }

  if (confessionData.text.length === 0) {
    return { valid: false, response: { status: 400, body: 'too short' } }
  }

  if (!categories.includes(confessionData.category)) {
    return { valid: false, response: { status: 400, body: 'category not in stuff' } }
  }

  return { valid: true }
}

function saveConfession(confessionData) {
  const confession = {
    id: nextConfessionId++,
    text: confessionData.text,
    category: confessionData.category,
    created_at: new Date()
  }

  confessions.push(confession)
  return confession
}

function listConfessions() {
  // Copy before sorting so a read does not reorder the canonical store as a side effect.
  const sortedConfessions = [...confessions].sort((first, second) => second.created_at - first.created_at)
  return { data: sortedConfessions, count: sortedConfessions.length }
}

function findConfessionById(confessionId) {
  return confessions.find(confession => confession.id === confessionId)
}

function filterConfessionsByCategory(category) {
  // Reverse chronological category results match the original endpoint while keeping filtering in the service layer.
  return confessions.filter(confession => confession.category === category).slice().reverse()
}

function deleteConfession(confessionId) {
  const confessionIndex = confessions.findIndex(confession => confession.id === confessionId)
  if (confessionIndex === -1) return undefined
  return confessions.splice(confessionIndex, 1)[0]
}

function isValidCategory(category) {
  return categories.includes(category)
}

function getCategories() {
  return categories
}

module.exports = {
  validateConfessionInput,
  saveConfession,
  listConfessions,
  findConfessionById,
  filterConfessionsByCategory,
  deleteConfession,
  isValidCategory,
  getCategories
}
