# API Contract *(Optional — API Projects)*

> **Purpose:** Define the exact agreement between frontend and backend so both layers stay aligned without guesswork.
> **Owner:** `backend-dev` *(Read by `frontend-dev` and `quality-security-reviewer`.)*

## 1. Base URL & Conventions

- **Base URL:** `[TODO: Base URL]` *(e.g., `http://127.0.0.1:8000` for local development)*
- **Content Type:** `application/json`

## 2. Endpoints

### `[TODO: METHOD] [TODO: /api/resource]`

- **Purpose:** [TODO: What this endpoint does]
- **Validation Rules:** [TODO: Required fields, types, max lengths]
- **Request Example:**
  ```json
  {
    "example": "[TODO]"
  }
  ```
- **Success Response (`[TODO: 200 / 201]`):**
  ```json
  {
    "status": "ok"
  }
  ```

## 3. Error Handling & Status Codes

| Status Code | Meaning | Standard Error Shape |
| :---: | --- | --- |
| `400` | Invalid input / validation failed | `{ "error": "[TODO: Plain message]" }` |
| `404` | Resource not found | `{ "error": "Not found" }` |
| `500` | Unexpected server error (no stack trace leaked) | `{ "error": "Internal server error" }` |
