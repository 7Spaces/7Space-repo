# Git Workflow Notes

## Useful Commands
- `git rebase -i HEAD~3` — squash or reword local commits before pushing
- `git bisect start` — binary search for regression commit
- `git switch -c feat/topic` — create and switch to a feature branch
## Commit Hygiene
- Keep commits atomic and focused on a single concern.
- Write imperative subject lines under 72 chars.
## Stashing Safely
- `git stash push -m "wip: parser"` keeps multiple stashes distinguishable.
