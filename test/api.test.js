const test = require('node:test')
const assert = require('node:assert/strict')
const http = require('node:http')
const { createApp } = require('../app')
const { deleteToken } = require('../config/env')

let server
let baseUrl

function request(method, path, body, headers = {}) {
  return new Promise((resolve, reject) => {
    const requestBody = body === undefined ? undefined : JSON.stringify(body)
    const requestHeaders = {
      ...(requestBody ? { 'content-type': 'application/json', 'content-length': Buffer.byteLength(requestBody) } : {}),
      ...headers
    }

    const requestUrl = new URL(path, baseUrl)
    const clientRequest = http.request(requestUrl, { method, headers: requestHeaders }, response => {
      let responseText = ''
      response.on('data', chunk => { responseText += chunk })
      response.on('end', () => {
        let parsedBody = responseText
        try { parsedBody = JSON.parse(responseText) } catch {}
        resolve({ status: response.statusCode, body: parsedBody })
      })
    })

    clientRequest.on('error', reject)
    if (requestBody) clientRequest.write(requestBody)
    clientRequest.end()
  })
}

test.before(async () => {
  server = createApp().listen(0)
  await new Promise(resolve => server.once('listening', resolve))
  baseUrl = `http://127.0.0.1:${server.address().port}`
})

test.after(async () => {
  await new Promise((resolve, reject) => server.close(error => error ? reject(error) : resolve()))
})

test('POST /api/v1/confessions creates a confession', async () => {
  const response = await request('POST', '/api/v1/confessions', { text: 'The deploy passed on the first try.', category: 'vibe-code' })
  assert.equal(response.status, 201)
  assert.equal(response.body.id, 1)
  assert.equal(response.body.category, 'vibe-code')
})

test('POST validates missing fields and invalid categories', async () => {
  const missingText = await request('POST', '/api/v1/confessions', { category: 'bug' })
  assert.equal(missingText.status, 400)
  assert.deepEqual(missingText.body, { msg: 'need text' })

  const invalidCategory = await request('POST', '/api/v1/confessions', { text: 'A valid confession.', category: 'other' })
  assert.equal(invalidCategory.status, 400)
  assert.equal(invalidCategory.body, 'category not in stuff')
})

test('GET list, item, and category endpoints return the created data', async () => {
  const list = await request('GET', '/api/v1/confessions')
  assert.equal(list.status, 200)
  assert.equal(list.body.count, 1)
  assert.equal(list.body.data[0].id, 1)

  const item = await request('GET', '/api/v1/confessions/1')
  assert.equal(item.status, 200)
  assert.equal(item.body.text, 'The deploy passed on the first try.')

  const category = await request('GET', '/api/v1/confessions/category/vibe-code')
  assert.equal(category.status, 200)
  assert.equal(category.body.length, 1)
  assert.equal(category.body[0].id, 1)
})

test('GET endpoints return the documented not-found and category errors', async () => {
  const missing = await request('GET', '/api/v1/confessions/999')
  assert.equal(missing.status, 404)
  assert.deepEqual(missing.body, { msg: 'not found' })

  const invalidCategory = await request('GET', '/api/v1/confessions/category/other')
  assert.equal(invalidCategory.status, 400)
  assert.deepEqual(invalidCategory.body, { msg: 'invalid category' })
})

test('DELETE requires the configured token and removes the confession', async () => {
  const forbidden = await request('DELETE', '/api/v1/confessions/1', undefined, { 'x-delete-token': 'wrong-token' })
  assert.equal(forbidden.status, 403)

  const deleted = await request('DELETE', '/api/v1/confessions/1', undefined, { 'x-delete-token': deleteToken })
  assert.equal(deleted.status, 200)
  assert.equal(deleted.body.msg, 'ok')
  assert.equal(deleted.body.item.id, 1)

  const afterDelete = await request('GET', '/api/v1/confessions/1')
  assert.equal(afterDelete.status, 404)
})
