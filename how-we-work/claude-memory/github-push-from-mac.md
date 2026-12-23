---
name: github-push-from-mac
description: "How to push Video-Scripts to GitHub from this Mac (SSH works, HTTPS has no saved login); videos go through Git LFS"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7dc1add9-1df5-4c06-a0a0-12f1ad8bcf52
  modified: 2026-12-21T21:01:41.511Z
---

The user's own repo is `LittleBanker1/Video-Scripts` (origin, HTTPS URL). The user forgets it exists, so when they talk about "uploading clips somewhere", remind them of it.

On this Mac, HTTPS git has no saved credentials, so `git fetch/push origin` fails without a prompt. Use the SSH key instead, without changing the remote:
`git fetch git@github.com:LittleBanker1/Video-Scripts.git +refs/heads/main:refs/remotes/origin/main` and `git push git@github.com:LittleBanker1/Video-Scripts.git main:main`. GitHub Desktop is also installed and logged in.

`*.mp4` is tracked with Git LFS (`git lfs install --local` done here). A push of a ~600 MB video takes more than 10 minutes, so run it in the background.

The repo's own CLAUDE.md (from the Windows PC) defines the workflow: „обнови чат“ / „актуализирай и качи“, work directly in `main`, update notes.md and chats/chat-log.md on each upload. See [[white-hero-prompt-workflow]].
