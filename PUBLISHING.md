# Publishing checklist

1. Review the specification and proposed budget. Confirm authorship and permission to publish all material. Apache-2.0 is selected; keep the standard `LICENSE` file intact. Check patent disclosure implications before making the repository public. Do not publish personal health, identity or account records.
2. For an existing GitHub repository, clone it and copy the extracted files into the working tree, including `.github` and `.gitignore`, without replacing `.git` or deleting unrelated existing files. Review any existing README or license before replacing it.
3. Run the tests and review the diff before committing:

```sh
python -m unittest discover -s tests -v
python -m axiom_lab demo
git status --short
git diff
git add .
git commit -m "Add AXIOM-0 Genesis 50K research proposal and reference scaffold"
git push
```

Configure your own Git identity and authenticate using GitHub-supported methods. Never commit credentials. Keep the repository private until the owner approves public release. Local tests do not establish remote CI success.

Suggested repository description: `Research specification and CPU-only reference scaffold for context-aware GPU performance diagnostics in decentralized AI infrastructure.`

Suggested topics: `gpu`, `depin`, `ai-infrastructure`, `research`, `anomaly-detection`, `reproducibility`.
