<div align="center">

# 🦊 GitLab CI Debug — skill Claude

**Un skill Claude Code qui diagnostique, vérifie et sécurise les pipelines GitLab CI/CD comme un ingénieur DevOps senior : trouver où la chaîne s'est arrêtée, prouver la cause, corriger la source sans rien affaiblir.**

![GitLab CI](https://img.shields.io/badge/GitLab_CI-19.x-FC6D26?logo=gitlab&logoColor=white)
![Claude Code](https://img.shields.io/badge/Claude_Code-skill-D97757?logo=anthropic&logoColor=white)
![Règles](https://img.shields.io/badge/règles_statiques-135-FC6D26)
![Tests](https://img.shields.io/badge/tests-28%2F28-3FB950)
![Évals](https://img.shields.io/badge/évals_difficiles-72%2F72-3FB950)
![Langue](https://img.shields.io/badge/langue-français-0055A4)

</div>

---

## 🎬 Les vidéos

| Vidéo | Durée | Ce qu'on y voit |
|---|---|---|
| [**Comment ça marche**](demo/video/gitlab-ci-debug-comment-ca-marche.mp4) | 1 min 48 | Ce que contient le skill, quand il se déclenche, la chaîne en 4 étapes, l'arbre de décision, les 3 modes, les scripts, les garde-fous |
| [**Démo : pipeline refusé**](demo/video/demo-gitlab-ci-debug.mp4) | 1 min 34 | Sur gitlab.com : pipeline rouge sans job → diagnostic par CI Lint → correctif → pipeline vert avec son pipeline enfant |
| [**Présentation (format LinkedIn)**](demo/video/linkedin-skills-devops.mp4) | 1 min 10 | Les 4 skills Kubernetes et GitLab CI, leur méthode, leurs garde-fous, les démos réelles et les résultats mesurés |
| [**Démo : job bloqué**](demo/video/demo-gitlab-lab11-pending.mp4) | 1 min 10 | Sur gitlab.com : aucun pipeline (workflow), puis job `pending` (tag de runner) → corrigés dans l'ordre → vert |

## 💡 Ce qu'il fait

Face à un pipeline cassé, on relance ou on ajoute `allow_failure: true`. Le skill fait l'inverse :

1. **Situer** où la chaîne s'est arrêtée : création du pipeline → prise par un runner → exécution → effet réel.
2. **Prouver** la cause : une ligne de CI Lint, de log ou de configuration.
3. **Corriger** la source, avec le plus petit changement.
4. **Vérifier** sur un vrai pipeline.

Il sert aussi à **relire un `.gitlab-ci.yml` avant de le pousser** et à faire la **revue de sécurité** d'un pipeline (secrets, includes, runners, déploiements).

Tout est détaillé, avec des diagrammes, dans **[`gitlab-ci-debug/README.md`](gitlab-ci-debug/README.md)**.

## 🚀 Installation

```bash
git clone https://github.com/taibi1995/gitlab-ci-debug-skill.git
cd gitlab-ci-debug-skill
./install.sh          # lien dans ~/.claude/skills (un `git pull` met à jour)
```

Puis, dans Claude Code, parle normalement :

```text
mon pipeline est rouge mais il n'y a aucun job
mon job reste en pending : « This job is stuck »
relis mon .gitlab-ci.yml avant que je pousse
un token apparaît dans le log du job release
```

**Prérequis** : Claude Code, Python 3 + PyYAML pour le vérificateur. `glab` (optionnel) pour le mode assisté, en lecture seule.

## 🔧 Les scripts (utilisables sans Claude)

| Script | Rôle | Sortie |
|---|---|---|
| `gitlab-ci-debug/scripts/check_gitlab_ci.py <.gitlab-ci.yml\|config.toml\|->` | 135 règles hors ligne : stages, needs/extends, rules et workflow, cache, rapports, déploiements, secrets, includes, images, runner | `2` erreur · `1` attention · `0` OK |
| `gitlab-ci-debug/scripts/gl_triage.py [-R groupe/projet] [id]` | Via `glab api` (GET seulement) : pipelines, jobs et `failure_reason`, fin des logs en échec (secrets masqués), CI Lint | lecture seule |

## 🧪 Comment il a été testé

- **28/28** tests de non-régression, **135/135** règles couvertes (`python3 gitlab-ci-debug/tests/run_tests.py`).
- **38 branches** de labs GitLab CI analysées : toutes les pannes prévues ont été détectées, et aucune erreur n'a été inventée sur les 19 solutions.
- **En vrai sur gitlab.com**, les 4 étapes de la chaîne : pipeline refusé, aucun pipeline, job `pending`, échec de script, cache inefficace.
- **Évaluations avec et sans le skill** : 6 scénarios classiques (25/25 contre 23/25), puis **6 pièges difficiles joués 3 fois et notés à l'aveugle : 72/72 (100 %) contre 66/72 (92 %)**, qualité 8,7/10 contre 7,7/10. [Détail et analyse honnête](gitlab-ci-debug/README.md#5-évaluations-difficiles--6-pièges-3-essais-chacun-notés-à-laveugle).

## 🙏 Sources

Les règles ont été extraites et **reformulées** à partir des cours GitLab CI de **[Stéphane Robert](https://blog.stephane-robert.info)**. Ses guides et ses labs sont la référence de ce projet.

Les skills Kubernetes du même auteur sont dans un dépôt à part : [kubernetes-devops-skills](https://github.com/taibi1995/kubernetes-devops-skills).

> ⚠️ Ce skill aide à diagnostiquer et à préparer des corrections. Il ne remplace ni la revue humaine, ni une procédure de changement en production.
