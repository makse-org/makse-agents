# Git Foundations • MakSe
Use a personal practice account, a public alias and a GitHub no-reply commit address. Never upload real candidate records, tokens, local paths, contact details or private links. Use Python 3.10+ and Git. On Windows use Git Bash and replace python3 with python if necessary.

## Start
01 · Daria. Create a public profile repository named exactly like your GitHub handle. Write more than 150 characters in the root README.md with a professional goal and three skills. Review the text yourself before publishing. The anonymous API check screens for common markers only. Review content and privacy with a human. Avoid email addresses and @ mentions.

02 · Zakaria. Create an empty personal GitHub repository named makse-git-sandbox with main as default. Publish only the contents of this directory, including hidden files, from a terminal. Use the alias you want in your public history. Replace USER and YOUR_NOREPLY_ADDRESS before running commands.

    git init -b main
    git config user.name "PracticeAlias"
    git config user.email "YOUR_NOREPLY_ADDRESS"
    git add README.md LICENSE .gitignore .github verify.py
    git commit -m "chore: initialize practice sandbox"
    git remote add origin https://github.com/USER/makse-git-sandbox.git
    git push -u origin main

03 · Zakaria. In a separate directory run git clone https://github.com/USER/makse-git-sandbox.git and enter the cloned folder. Repeat the two git config commands. Run python3 verify.py --env. Inspect env-check.txt, then commit it. Only the Git version should appear.

## Practice on main
After each exercise use git add FILE, git diff --staged, git commit -m "MESSAGE" and git push. Review the Actions summary. A push gives a progress report, not a certificate. Before each step optionally run git tag mission-04-start (replace 04). To revisit without losing work, use git worktree add -b retry-04 ../retry-04 mission-04-start. Keep tags local.

04 · Maia. Put exactly three nonempty lines in notes/day1.md. Use the exact commit message docs: add day 1 goal.

05 · TestDriven. Create two nonempty files a.txt and b.txt. Run git add a.txt, git status and python3 verify.py --stage before committing only a.txt. Move b.txt outside the clone afterward. The remote cannot see unstaged files.

06 · Maistre. Read git log --oneline -n 5. Find the root with git rev-list --max-parents=0 main and inspect it with git show -s --format=%an ROOT_SHA. In notes/log-audit.md write the first seven SHA characters on line one and the root author alias on line two. Stop if the author is private.

07 · TestDriven. Append a new, distinct fourth line to notes/day1.md. Compare git diff with git diff --staged before and after staging. Copy the exact added line including its leading + into notes/diff.md and explain the difference below. Commit both files and push main before continuing.

08 · Maia. Run git switch -c feat/profile-bio. Add a fictional learning goal to notes/bio.md. Commit on this branch. Check git log main..HEAD. No more direct main commits.

09 · Zakaria. Run git push -u origin feat/profile-bio. Compare git ls-remote origin refs/heads/feat/profile-bio with git rev-parse HEAD. For local checks run git fetch origin then python3 verify.py USER while on the feature branch. The PR item remains unchecked locally.

10 · TestDriven and Daria. Open a same-repository PR from feat/profile-bio to main. Keep all three template headings. Write a specific paragraph under each. Wait for verify to pass and request human feedback. Do not merge before review. If the public profile API fails, check visibility and retry later. A successful run proves artifact checks only. The reviewer asks for a live staged diff, the learner's reasoning and a response to feedback.

## Volunteer handover
Use a separate public issue agreed with the project maintainer. Reference your practice PR, reproduce the issue, add a failing test and submit a focused fix. Never send sandbox files to the shared project. A mentor reviews the evidence before any skills claim is exported.
