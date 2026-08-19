const path = require('node:path')
const dotenv = require('dotenv')

// Load one local configuration source so deployment settings can change without editing business logic.
dotenv.config({ path: path.resolve(process.cwd(), '.env') })

const categories = Object.freeze(['bug', 'deadline', 'imposter', 'vibe-code'])

module.exports = Object.freeze({
  port: Number(process.env.PORT || 3000),
  deleteToken: process.env.DELETE_TOKEN || 'development-delete-token',
  apiBasePath: process.env.API_BASE_PATH || '/api/v1',
  maxConfessionLength: Number(process.env.MAX_CONFESSION_LENGTH || 500),
  categories
})
