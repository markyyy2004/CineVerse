# CineVerse Administrator Guide & Manual

Welcome to the **CineVerse Admin & Catalog Control Architecture Guide**.

CineVerse operates on a **source of truth model** where CineVerse itself is the authoritative master catalog for movies. The administrator controls catalog metadata, while public platform users generate interaction data (ratings, reviews, watchlists, follows, community discussions) that power the recommendation engine.

---

## 1. Security & Account Architecture

CineVerse enforces a strict **Two-Role Authorization Model**:

- **`ADMIN`**: Solely assigned to the project owner/administrator.
- **`USER`**: Public accounts registered via the web application or API.

### Security Guarantees:
1. **No Public Admin Registration**: There is no public `/register-admin` endpoint and no role selection field in registration. All public registrations default server-side to `role = USER`.
2. **Server-Side Authorization**: Hiding admin UI buttons alone is not security. All `/api/v1/admin/*` endpoints strictly require JWT tokens bearing `role: "ADMIN"`. Unauthenticated requests yield `HTTP 401 Unauthorized`; non-admin user requests yield `HTTP 403 Forbidden`.
3. **No Self-Promotion**: Platform users cannot alter their role through profile edit endpoints or request parameters.

---

## 2. Admin Account Bootstrap Command

To create or promote the single administrator account, execute the secure CLI command from the repository root:

```bash
python -m scripts.create_admin
```

### Interactive Usage:
```text
Admin username [default: admin]: admin
Admin email [default: admin@cineverse.com]: admin@cineverse.com
Admin password: ••••••••••••
Confirm password: ••••••••••••

[OK] Administrator account 'admin' (admin@cineverse.com) created successfully.
```

### Automated / CLI Usage:
```bash
python -m scripts.create_admin --username admin --email admin@cineverse.com --password AdminPassword123! --force
```

---

## 3. Administrator Features & Capabilities

Log in at `/login` with your Admin credentials. Upon successful authentication, you are automatically redirected to the **Admin Control Center** at `/admin/dashboard`.

### Feature Summary:

| Feature Area | Description | Endpoints |
| :--- | :--- | :--- |
| **Movie Catalog CRUD** | Add, edit, update, or soft-delete movies in the master catalog. | `GET/POST /api/v1/admin/movies`, `PUT/DELETE /api/v1/admin/movies/{id}` |
| **Media & Poster Assets** | Update poster URL, backdrop URL, and preview rendering. | `POST/PUT /api/v1/admin/movies` |
| **IMDb Data Control** | Manually maintain `imdb_rating`, `imdb_vote_count`, and `imdb_url`. | `POST/PUT /api/v1/admin/movies` |
| **YouTube Trailers** | Paste any YouTube video URL; system extracts `youtube_video_id` for embedding. | `POST/PUT /api/v1/admin/movies` |
| **Featured & Trending** | Mark movies as `featured` or `trending` for public homepage banners. | `POST/PUT /api/v1/admin/movies` |
| **User Moderation** | Deactivate or reactivate platform user accounts. | `GET /api/v1/admin/users`, `PUT /api/v1/admin/users/{id}/status` |
| **Review Moderation** | Inspect public text reviews and remove inappropriate content. | `GET /api/v1/admin/reviews`, `DELETE /api/v1/admin/reviews/{id}` |
| **System Analytics** | View real database counts (movies, users, ratings, reviews, watchlists). | `GET /api/v1/admin/analytics` |
| **Audit Logs** | View chronological admin activity logs. | `GET /api/v1/admin/logs` |

---

## 4. Master Movie Management Workflow

### Adding a New Movie:
1. Navigate to `/admin/movies/new` (or click **+ Add Movie** on the Admin Header).
2. Enter the **Movie Title**, **Original Title**, **Release Year**, **Runtime**, and **Plot Overview**.
3. Provide high-resolution **Poster URL** and **Backdrop URL**.
4. Paste the **YouTube Trailer URL** (e.g. `https://www.youtube.com/watch?v=YoHD9XEInc0`).
5. Enter official **IMDb Rating** (0.0 to 10.0), **Vote Count**, and **IMDb Source URL**.
6. Check **Featured** or **Trending** toggles if desired.
7. Click **Save Movie Changes**.

### Public Movie Page Rendering:
- **IMDb Rating Badge**: Displays explicit `IMDb 9.0 / 10` badge.
- **CineVerse Rating Badge**: Displays user-generated `CineVerse 4.8 / 5` rating.
- **Watch Trailer Player**: Clicking **Watch Trailer** opens an embedded YouTube player matching `youtube_video_id`. If no trailer URL was entered, displays *"Trailer currently unavailable"*.

---

## 5. Testing & Verification

To run the dedicated admin security and functionality test suite:

```bash
python -m pytest tests/test_admin.py -v
```

Tests verify:
- Public registration defaults to `role = USER`.
- Public registration ignores `role = ADMIN` payload injection.
- Unauthenticated access to `/api/v1/admin/*` returns `401 Unauthorized`.
- Non-admin user access to `/api/v1/admin/*` returns `403 Forbidden`.
- Admin user access returns `200 OK` and executes movie CRUD, poster updates, IMDb metadata separation, and user status toggling.
