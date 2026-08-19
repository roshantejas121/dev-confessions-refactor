# Refactor Change Log

## Section 1: Variable Renames

| Old Name | New Name | Why |
|---|---|---|
| `app` | `app` within `createApp()` | The application is now created by a factory, which makes the Express instance importable for tests without opening a listener. |
| `x` | `nextConfessionId` | The value is an ID counter; the new name states exactly what it tracks. |
| `d` | `confessionData` | The request body contains the submitted confession data, not an arbitrary value. |
| `r` | `req.params` / named route parameters | Route parameters are accessed directly where used, eliminating an ambiguous alias. |
| `t` | named route handler functions | The old mode flag hid behavior behind strings; explicit handlers communicate the operation. |
| `tmp` | `confession` | The object is the persisted confession, not a temporary value. |
| `arr` | `sortedConfessions` | The name explains both the collection contents and the ordering guarantee. |
| `result` | `confessionResponse` | The object is the list endpoint response containing data and count. |
| `i` | `confessionId` | The integer represents a confession identifier. |
| `info` | `confession` | The lookup result is a confession record. |
| `cat` | `category` | The route parameter is a confession category. |
| `cats` | `categories` | The collection contains the supported category names. |
| `stuff` | `categoryConfessions` / filtered result | The value is a category-filtered confession list. |
| callback `x` | `confession` | The callback receives one confession record. |
| `handler` | `confessionIndex` | The value is the index of the record to delete. |
| `res2` | `deletedConfession` | The value is the record removed from the store. |
| `startStr` | startup log template | The startup message is now derived directly from the configured port. |

## Section 2: Function Splits

### `handleAll()` split into:

- `validateConfessionInput()` — validates required fields, the text length boundary, and the supported category before any write.
- `saveConfession()` — performs the single in-memory persistence operation and assigns the next ID.
- `formatConfessionResponse()` — shapes a confession response consistently.
- `listConfessions()` — returns a reverse-chronological list response without mutating the store.
- `findConfessionById()` — performs one record lookup.
- `filterConfessionsByCategory()` — returns category-specific records.
- `deleteConfession()` — performs one deletion by ID.

Why: the original dispatcher combined validation, persistence, sorting, lookup, filtering, deletion, logging, and HTTP response handling behind a mode string. Splitting these responsibilities makes the business rules independently testable and lets routes delegate immediately.

## MVC and Configuration Decisions

| Decision | Implementation | Reason |
|---|---|---|
| Routes | `routes/confessionRoutes.js` | Routes only map HTTP methods and paths to controllers. |
| Controllers | `controllers/confessionController.js` | Controllers extract request data, call services, and send responses; they do not own persistence. |
| Services | `services/confessionService.js` | All confession validation and in-memory data operations live behind named functions. |
| Environment configuration | `config/env.js` plus `.env.example` | Port, delete token, API base path, and maximum text length are configurable without changing source. |
| Server lifecycle | `server.js` | Startup is separate from `app.js`, allowing endpoint tests to bind an ephemeral port. |
| Tests | `test/api.test.js` | Every original endpoint is exercised, including success, validation, authorization, and not-found behavior. |

## Compatibility Notes

The original endpoint paths remain available under `/api/v1`. The refactor preserves the original success payload fields, validation statuses, category values, delete header name, and error response messages for the documented request shapes. The only intentional configuration change is that the delete token is read from `DELETE_TOKEN`; local development uses the safe default from `config/env.js`, while deployments should provide a real secret through the environment.
