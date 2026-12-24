# Working together on GitHub

## Proposed Scrum plan

Use two or three students. Student A owns data and enrollment. Student B owns the web screens and drafts. Student C coordinates tests and release. With two students split C's tasks. Rotate the person leading the daily check-in. Each developer reviews the other person's changes.

| Proposed sprint | Backlog and owner | Review evidence |
|---|---|---|
| 1 • week 1 | A creates tables, B builds sign-in, C checks keys | Show the ERD, an empty course and a rejected duplicate enrollment. |
| 2 • week 2 | A adds reports, B delivers lesson and draft screens, C checks permissions | Demonstrate 84 → 87, CSV/JSON, one quiz and one summary. |
| 3 • week 3 | A verifies exports, B checks prompt quality, C runs tests and delivery | Attach test logs, review risks, rehearse the demo and tag the reviewed version. |

Plan stories at the start. At a short daily meeting share progress, next action and blockers. Move each issue from To do to In progress to Review to Done. End each sprint with a demonstration and one improvement for next time. A story is done when its acceptance check passes, a teammate has reviewed it, documentation is current and no credentials are present.

## Restore the local history

From the outer distribution folder containing `EduTrack.bundle`, use Git in a terminal. Clone into a new folder, separate from the ready-to-run copy.

```sh
git clone EduTrack.bundle EduTrack-team
cd EduTrack-team
git log --graph --oneline --all
git remote rename origin starter
```

The bundle contains implementation branches and local merge commits. It records the project build, not student collaboration. Team members should use their own identities for actual contributions. Git history does not include the Windows wheel cache, which the launcher can replace by installing online.

## Create real evidence as a team

One member creates an empty private GitHub repository called EduTrack, invites the other members and replaces YOUR_ACCOUNT below. Keep the repository empty on creation so that histories match.

```sh
git remote add origin https://github.com/YOUR_ACCOUNT/EduTrack.git
git push -u origin main
```

Other students clone the GitHub repository. Each student starts from a current main branch. For example, student A can improve a glossary example and the matching test. Student B can add an acceptance test for Hana's empty dashboard.

```sh
git switch main
git pull --ff-only
git switch -c feature/glossary-example
```

Make and test the actual change before staging it.

```sh
python -m unittest discover -s tests -v
git add lessons.py tests/test_project.py
git diff --cached
git commit -m "Improve a glossary example and check its quiz answer"
git push -u origin feature/glossary-example
```

Open a pull request into main. Use the supplied template. A different student should try the feature, leave a specific review comment and approve after any fixes. Merge after tests pass. Repeat with a second student as author on a different feature branch. Save both PR links and the CI run link. Never invent approval records. If a change breaks main, use a reviewed revert PR.

## Continuous integration and delivery

GitHub Actions reads `.github/workflows/ci.yml`. Pull requests and main pushes install dependencies, run the Python and Selenium suites, build the Docker service, check health and run JMeter. Load results are uploaded when available. A successful version tag packages the tracked source into a downloadable release artifact. This is continuous delivery to an artifact, with no public server deployment.

After a real review and a green run on main, use a new version number, for example `git tag v1.0.0` and `git push origin v1.0.0`. Check Actions for the artifact. If a job fails, open the first failed step, reproduce it from the README, correct it on a branch and request another review.

## Monitoring drill

Open /health while the app runs. Expect status ok and database ready. Request /reports as Maya and locate a 403 status in the terminal. For a failed health check, examine the service logs and database volume before restarting. Never post real logs with personal information.
