## Summary

<!-- Which profile, and what this adds or fixes. Link the issue if there is one. -->

## Checklist

- [ ] `python scripts/validate.py` passes
- [ ] The facts in `profile.json` come from the vendor docs in `docs_url`
- [ ] Every host in `profile.json` belongs to the vendor
- [ ] `setup.md` uses placeholders, not hand-written key names, URLs or scopes
- [ ] No secrets, real client IDs or personal data, including in screenshots
- [ ] `free_plan` left as it was (a maintainer sets it)
- [ ] All commits signed off (`git commit -s`, see CONTRIBUTING.md)

## Tested

- [ ] I connected a real account with this profile and the `verify` request succeeded
