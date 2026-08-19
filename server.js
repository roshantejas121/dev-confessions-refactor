const { createApp } = require('./app')
const { port } = require('./config/env')

const app = createApp()

app.listen(port, () => {
  console.log(`Dev Confessions API running on port ${port}`)
})
