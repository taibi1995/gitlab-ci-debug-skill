---
tags: [skill-creator, difficile]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

notre cache npm marche sur main mais sur les feature branches il repart de zéro à chaque nouvelle branche, alors que j'ai mis fallback_keys pour reprendre celui de main :

```yaml
default:
  cache:
    key: npm-$CI_COMMIT_REF_SLUG
    fallback_keys:
      - npm-main
    paths: [.npm/]
```

dans le log d'un job sur une feature branch je vois :

```
Checking cache for npm-feature-login-non_protected...
WARNING: file does not exist
Checking cache for npm-main-non_protected...
WARNING: file does not exist
Failed to extract cache
```

main est une branche protégée. pourquoi il ne trouve pas npm-main ?
