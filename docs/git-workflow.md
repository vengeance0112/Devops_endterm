# Git workflow and conflict

The monitoring feature was merged into main through [PR #1](https://github.com/vengeance0112/Devops_endterm/pull/1). The setup feature branched from the same starting point and went through [PR #2](https://github.com/vengeance0112/Devops_endterm/pull/2).

Both branches deliberately edited the same verification paragraph in README.md. On the setup branch, running git fetch origin main followed by git merge origin/main produced a content conflict. Git status showed README.md as UU and git ls-files --unmerged showed the base and both edited versions.

The resolution combines the Windows /health verification after setup or restart with inspection of the timestamped monitoring log. I staged README.md and this note, committed the merge, checked the combined installation and pushed the resolved branch for PR #2.
