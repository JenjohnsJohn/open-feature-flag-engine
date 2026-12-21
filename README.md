# open-feature-flag-engine

Assign repeatable rollout cohorts for feature flags.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Try `enabled("catalog", "sample", 25)` from app.py. Keep the two keys unchanged when increasing the rollout percentage to preserve existing assignments.

## Limitations

Cohorts are deterministic and approximate. Never use these buckets for authorization.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
