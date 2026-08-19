const express = require('express')
const { apiBasePath } = require('./config/env')
const confessionRoutes = require('./routes/confessionRoutes')

function createApp() {
  const app = express()
  app.use(express.json())
  app.use(apiBasePath, confessionRoutes)
  return app
}

module.exports = { createApp }
