# DevTask-Manager

## Repository Analyst workflow setup

The manually triggered Repository Analyst workflow uses GitHub Copilot and
requires the `COPILOT_GITHUB_TOKEN` Actions secret:

1. Create a fine-grained personal access token owned by your user account, with
   **Account permissions → Copilot Requests: Read**. The account must have an
   active Copilot license.
2. In the repository's **Settings → Secrets and variables → Actions**, add the
   token as a repository secret named `COPILOT_GITHUB_TOKEN`. Do not commit the
   token to the repository.
3. Run **repository-analyst** from the Actions tab. If activation still
   reports that the secret is missing, check its exact name and, for an
   organization secret, confirm that this repository has access to it.

See the [gh-aw authentication reference](https://github.github.com/gh-aw/reference/auth/#copilot_github_token)
for details.