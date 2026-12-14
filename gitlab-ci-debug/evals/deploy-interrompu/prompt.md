---
tags: [skill-creator, difficile]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

gros souci hier : le job deploy-prod a été annulé en plein milieu (moitié des serveurs en nouvelle version, moitié en ancienne). dans le pipeline il est marqué 'canceled' et il y avait un autre pipeline lancé juste après par un push sur main. on a 'Auto-cancel redundant pipelines' activé dans les settings. extrait :

```yaml
default:
  interruptible: true
  image: alpine:3.22

deploy-prod:
  stage: deploy
  environment: production
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
  script:
    - ./rolling-deploy.sh
```

je pensais désactiver auto-cancel pour tout le projet. ok ?
