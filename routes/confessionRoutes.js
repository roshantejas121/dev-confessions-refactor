const express = require('express')
const confessionController = require('../controllers/confessionController')

const confessionRouter = express.Router()

confessionRouter.post('/confessions', confessionController.createConfession)
confessionRouter.get('/confessions', confessionController.getAllConfessions)
confessionRouter.get('/confessions/category/:category', confessionController.getConfessionsByCategory)
confessionRouter.get('/confessions/:id', confessionController.getConfessionById)
confessionRouter.delete('/confessions/:id', confessionController.deleteConfession)

module.exports = confessionRouter
