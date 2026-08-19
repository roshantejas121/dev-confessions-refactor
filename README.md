# Dev Confessions

Dev Confessions is an anonymous confession API for developers to share bugs, deadline stress, imposter syndrome, and vibe-coding sessions. This version refactors the original one-file Express application into a small MVC structure while preserving the existing API contract.

## Live Deployment

The verified public demonstration deployment is available at **https://3000-ij7ev4vmxo2piudnwwov7-6e18a834.sg1.manus.computer**. The service exposes the API under `/api/v1`.

## Demonstration Video

The two-minute walkthrough is available on [Google Drive](https://drive.google.com/file/d/13iKyhxWH0-rqfpsrsPGUFP9AupyZjh1I/view?usp=sharing) with anyone-with-the-link viewer access.

## Refactoring Summary

The original `app.js` combined configuration, routing, validation, persistence, response formatting, logging, and server startup. The refactored application separates those responsibilities into routes, controllers, services, configuration, and a dedicated server entry point.

| Layer | Responsibility | Location |
|---|---|---|
| Routes | Map HTTP methods and paths to controllers. | `routes/confessionRoutes.js` |
| Controllers | Extract request data, invoke services, and send responses. | `controllers/confessionController.js` |
| Services | Validate and manipulate confession data. | `services/confessionService.js` |
| Configuration | Read environment-backed runtime settings. | `config/env.js` |
| Application | Compose middleware and routes without starting a listener. | `app.js` |
| Server | Start the HTTP listener for local or deployed execution. | `server.js` |

The pre-refactor findings are recorded in [`AUDIT.md`](./AUDIT.md), and every rename and design decision is recorded in [`CHANGES.md`](./CHANGES.md).

## API Endpoints

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/api/v1/confessions` | Return all confessions in reverse chronological order. |
| `POST` | `/api/v1/confessions` | Create a confession with `text` and one supported `category`. |
| `GET` | `/api/v1/confessions/:id` | Return one confession by numeric ID. |
| `GET` | `/api/v1/confessions/category/:category` | Return confessions for `bug`, `deadline`, `imposter`, or `vibe-code`. |
| `DELETE` | `/api/v1/confessions/:id` | Delete one confession with the configured `x-delete-token` header. |

### Example Request

```bash
curl -X POST http://localhost:3000/api/v1/confessions \\
  -H 'Content-Type: application/json' \\
  -d '{"text":"The deploy passed on the first try.","category":"vibe-code"}'
```

## Run Locally

```bash
cp .env.example .env
npm install
npm start
```

The default local port is `3000`. Set `PORT`, `DELETE_TOKEN`, `API_BASE_PATH`, or `MAX_CONFESSION_LENGTH` in `.env` to override the defaults. Never commit a real `.env` file.

## Test

```bash
npm test
```

The Node.js test suite starts the app on an ephemeral port and covers every original endpoint, including validation errors, category filtering, authorization, deletion, and not-found behavior.

## Project Structure

```text
config/env.js                    Environment-backed configuration
controllers/confessionController.js HTTP request and response orchestration
routes/confessionRoutes.js       Thin Express router
services/confessionService.js    Validation and business logic
app.js                           Importable Express app factory
server.js                        Runtime server startup
test/api.test.js                 Endpoint regression tests
AUDIT.md                         Pre-refactor problem inventory
CHANGES.md                       Refactor decision log
```
