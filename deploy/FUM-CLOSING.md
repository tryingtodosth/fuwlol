# Closing `fuw.lol/fum`

Decided by the owner on 2026-12-26: the general copy of MedApp at `fuw.lol/fum` is redundant beside
<https://medapp.net>. **`/lsd` stays**, and so does the API (`/api/wum/`, `/api/feedback/`,
`/api/newsletter/`, `/api/vetdir/`), which medapp.net and `/lsd` use.

Two branches, one after the other. **A push to `main` on GitHub deploys**, so each step is a push.

| Step | Branch | What people see |
|---|---|---|
| 1 | `fum-notice` | `/fum` works as before, with a bar: this copy will close, save your data, open it on medapp.net |
| 2 | `fum-closed` (on top of step 1) | every `/fum` address shows one page: MedApp is on medapp.net, and how to bring your data |

Both start from the commit that was deployed on 2026-12-26 (`origin/main`), not from the local
`main`, which held five other commits nobody had deployed.

## What happens to people's data

- **The record** is in each person's browser, stored under `https://fuw.lol`. This server never had
  it and cannot move it. `/lsd` is the same app on the same origin and reads the same storage, so
  **`/lsd/export` still saves a record made at `/fum` after `/fum` is gone**. medapp.net's `/restore`
  opens that file. Checked 2026-12-26 with a throwaway person on the live sites.
- **Accounts and publications** are rows in the database here. medapp.net uses the same API: the same
  username and password work there.
- What `/restore` does not bring back: sharing permissions, the access log, booking requests.
- Closing step 2 must keep `/lsd` for as long as people may still want their record.

## Step 1

1. Push `fum-notice` as `main`.
2. `https://fuw.lol/fum/en/today`: the bar is there, both links open, *Hide* hides it in that tab.
   `/lsd/` and `/` have no bar.
