const { deleteToken } = require('../config/env')
const confessionService = require('../services/confessionService')

function formatConfessionResponse(confession) {
  // Keep response shaping in one place so future fields can be added without changing persistence rules.
  return {
    id: confession.id,
    text: confession.text,
    category: confession.category,
    created_at: confession.created_at
  }
}

function createConfession(req, res) {
  const validation = confessionService.validateConfessionInput(req.body)
  if (!validation.valid) {
    return res.status(validation.response.status).send(validation.response.body)
  }

  const savedConfession = confessionService.saveConfession(req.body)
  console.log(`added one info ${savedConfession.id}`)
  return res.status(201).json(formatConfessionResponse(savedConfession))
}

function getAllConfessions(req, res) {
  const confessionResponse = confessionService.listConfessions()
  console.log('fetching all data result')
  return res.json(confessionResponse)
}

function getConfessionById(req, res) {
  const confessionId = Number.parseInt(req.params.id, 10)
  const confession = confessionService.findConfessionById(confessionId)

  if (!confession) {
    return res.status(404).json({ msg: 'not found' })
  }

  if (!confession.text) {
    return res.status(500).send('broken')
  }

  console.log(`found info with ${confession.text.length} chars`)
  return res.json(formatConfessionResponse(confession))
}

function getConfessionsByCategory(req, res) {
  const category = req.params.category
  if (!confessionService.isValidCategory(category)) {
    return res.status(400).json({ msg: 'invalid category' })
  }

  return res.json(confessionService.filterConfessionsByCategory(category).map(formatConfessionResponse))
}

function deleteConfession(req, res) {
  if (req.headers['x-delete-token'] !== deleteToken) {
    return res.status(403).json({ msg: 'no permission' })
  }

  if (!req.params.id) {
    return res.status(400).send('no id')
  }

  const confessionId = Number.parseInt(req.params.id, 10)
  const deletedConfession = confessionService.deleteConfession(confessionId)
  if (!deletedConfession) {
    return res.status(404).json({ msg: 'not found buddy' })
  }

  console.log('deleted something')
  return res.json({ msg: 'ok', item: formatConfessionResponse(deletedConfession) })
}

module.exports = {
  createConfession,
  getAllConfessions,
  getConfessionById,
  getConfessionsByCategory,
  deleteConfession,
  formatConfessionResponse
}
