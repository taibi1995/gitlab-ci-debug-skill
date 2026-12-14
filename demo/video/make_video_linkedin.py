#!/usr/bin/env python3
"""Vidéo LinkedIn (carrée 1080x1080, lisible sans le son) : les skills Claude Code pour Kubernetes et GitLab CI,
leur méthode, leurs garde-fous et leurs résultats mesurés. Les captures viennent des démos réelles.

Usage : python make_video_linkedin.py <captures-gitlab-lab18> <video-k8s.mp4> chiffres.json sortie.mp4
"""
import json
import math
import subprocess
import sys

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

W = H = 1080
FPS = 30
DJ = "/usr/share/fonts/truetype/dejavu/"


def F(n, b=False, mono=False):
    nom = ("DejaVuSansMono" if mono else "DejaVuSans") + ("-Bold" if b else "") + ".ttf"
    return ImageFont.truetype(DJ + nom, n)


BG = (13, 17, 23); PANEL = (22, 27, 34); FG = (201, 209, 217); DIM = (125, 133, 144); WHITE = (240, 246, 252)
GREEN = (63, 185, 80); RED = (248, 81, 73); BLUE = (88, 166, 255); ORANGE = (217, 119, 87); YELLOW = (210, 153, 34)
K8S = (50, 108, 229); GL = (252, 109, 38)

SRC_GL, SRC_K8S, CHIFFRES, OUT = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])), sys.argv[4]
ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                       "-crf", "19", "-preset", "medium", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
dernier = [Image.new("RGB", (W, H), BG)]
TOTAL_S = 70.2
temps = [0.0]


def barre(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, H - 8, W, H), fill=(30, 35, 42))
    d.rectangle((0, H - 8, int(W * min(1, temps[0] / TOTAL_S)), H), fill=ORANGE)


def emit(img, s):
    for _ in range(int(s * FPS)):
        fr = img.copy(); barre(fr); ff.stdin.write(fr.tobytes()); temps[0] += 1 / FPS
    dernier[0] = img


def fondu(img, n=9):
    a = dernier[0]
    for i in range(1, n + 1):
        fr = Image.blend(a, img, i / n); barre(fr); ff.stdin.write(fr.tobytes()); temps[0] += 1 / FPS
    dernier[0] = img


def centre(d, y, txt, font, col):
    d.text(((W - d.textlength(txt, font=font)) / 2, y), txt, font=font, fill=col)


def wrap(d, txt, font, larg):
    mots, lignes, cur = txt.split(), [], ""
    for m in mots:
        t = (cur + " " + m).strip()
        if d.textlength(t, font=font) <= larg:
            cur = t
        else:
            lignes.append(cur); cur = m
    return lignes + [cur]


def entete(d, etiquette, col=ORANGE):
    d.text((60, 52), etiquette.upper(), font=F(26, True), fill=col)
    d.rectangle((60, 92, 140, 97), fill=col)


def legende(img, txt, col=WHITE):
    d = ImageDraw.Draw(img)
    lignes = wrap(d, txt, F(36, True), W - 140)
    y0 = H - 60 - len(lignes) * 48
    d.rectangle((0, y0 - 30, W, H), fill=BG)
    d.rectangle((60, y0 - 4, 68, y0 + len(lignes) * 48 - 10), fill=ORANGE)
    for i, l in enumerate(lignes):
        d.text((90, y0 + i * 48), l, font=F(36, True), fill=col)


def nouvelle():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def capture(img, chemin, boite, zone, cadre=None):
    """Colle une capture recadrée dans `zone` (x0, y0, x1, y1), avec une fenêtre façon navigateur."""
    im = Image.open(chemin).convert("RGB")
    boites = boite if isinstance(boite[0], tuple) else (boite,)
    parts = [im.crop(b) for b in boites]
    src = Image.new("RGB", (max(p.width for p in parts), sum(p.height for p in parts) + 12 * (len(parts) - 1)), (24, 20, 30))
    yy = 0
    for p_ in parts:
        src.paste(p_, (0, yy)); yy += p_.height + 12
    x0, y0, x1, y1 = zone
    r = min((x1 - x0) / src.width, (y1 - y0 - 34) / src.height)
    src = src.resize((int(src.width * r), int(src.height * r)), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    cx = x0 + ((x1 - x0) - src.width) // 2
    d.rounded_rectangle((cx - 2, y0, cx + src.width + 2, y0 + 34 + src.height + 2), 10, fill=(33, 38, 45))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((cx + 14 + i * 20, y0 + 11, cx + 26 + i * 20, y0 + 23), fill=c)
    img.paste(src, (cx, y0 + 34))
    if cadre:
        a, b, c2, e = cadre
        d.rounded_rectangle((cx + a * r, y0 + 34 + b * r, cx + c2 * r, y0 + 34 + e * r), 8, outline=ORANGE, width=5)


# 1. accroche ------------------------------------------------------------------------------------------------
for k in range(3):
    img, d = nouvelle()
    lignes = [("Pipeline rouge à 2 h du matin.", RED), ("Pod en CrashLoopBackOff.", RED),
              ("Et si Claude déboguait comme un ingénieur DevOps senior ?", WHITE)]
    y = 300
    for i, (t, c) in enumerate(lignes[:k + 1]):
        f = F(54, True) if i < 2 else F(50, True)
        for l in wrap(d, t, f, W - 160):
            centre(d, y, l, f, c); y += 70
        y += 40
    fondu(img, 8); emit(img, 1.3 if k < 2 else 2.6)

# 2. le réflexe à éviter -----------------------------------------------------------------------------------
img, d = nouvelle(); entete(d, "Le réflexe sous pression")
for i, t in enumerate(["« Relance, ça passera »", "allow_failure: true", "Supprimer la probe", "Décocher « Protected »",
                       "privileged = true"]):
    y = 170 + i * 108
    d.rounded_rectangle((120, y, W - 120, y + 82), 14, fill=(45, 22, 24))
    t_w = d.textlength(t, font=F(40, True))
    d.text(((W - t_w) / 2, y + 17), t, font=F(40, True), fill=RED)
    d.line((150, y + 41, W - 150, y + 41), fill=RED, width=4)
legende(img, "Ça fait passer le pipeline… et ça cache la panne ou ouvre une faille.")
fondu(img); emit(img, 4.2)

# 3. les 4 skills -------------------------------------------------------------------------------------------
img, d = nouvelle(); entete(d, "J'ai construit 4 skills Claude Code")
skills = [("k8s-incident-debug", "Diagnostiquer un incident en 4 niveaux", K8S),
          ("k8s-manifest-check", "Vérifier un YAML avant kubectl apply", K8S),
          ("k8s-cluster-ops", "etcd, sauvegardes, certificats, upgrades", K8S),
          ("gitlab-ci-debug", "Diagnostiquer, relire et sécuriser un pipeline", GL)]
for i, (n, t, c) in enumerate(skills):
    y = 150 + i * 150
    d.rounded_rectangle((70, y, W - 70, y + 128), 16, fill=PANEL, outline=c, width=4)
    d.text((100, y + 20), n, font=F(40, True, True), fill=c)
    d.text((100, y + 76), t, font=F(32), fill=FG)
legende(img, "Un skill = une méthode, des fiches de référence et des scripts, que Claude charge tout seul.")
fondu(img); emit(img, 5.0)

# 4. la méthode commune ------------------------------------------------------------------------------------
etapes = [("1", "SITUER", "où la chaîne s'est arrêtée"), ("2", "PROUVER", "une ligne de log, de lint, un event"),
          ("3", "CORRIGER", "la source, changement minimal"), ("4", "VÉRIFIER", "sur le vrai système")]
for k in range(1, 5):
    img, d = nouvelle(); entete(d, "La même méthode partout")
    for i, (n, t, s) in enumerate(etapes):
        y = 160 + i * 150
        act = i < k
        d.ellipse((90, y, 190, y + 100), fill=ORANGE if act else PANEL)
        d.text((140 - d.textlength(n, font=F(50, True)) / 2, y + 18), n, font=F(50, True), fill=BG if act else DIM)
        d.text((230, y + 6), t, font=F(48, True), fill=WHITE if act else (60, 66, 74))
        d.text((230, y + 64), s, font=F(30), fill=FG if act else (50, 56, 64))
    legende(img, "Jamais de correctif « au feeling » : chaque hypothèse est prouvée avant d'agir.")
    fondu(img, 6); emit(img, 1.2 if k < 4 else 2.4)


# 5-6. les deux chaînes ---------------------------------------------------------------------------------------
def chaine(titre, couleur, maillons, leg):
    img, d = nouvelle(); entete(d, titre, couleur)
    for i, (t, s) in enumerate(maillons):
        y = 165 + i * 160
        d.rounded_rectangle((120, y, W - 120, y + 120), 16, fill=PANEL, outline=couleur, width=4)
        d.text((150, y + 18), t, font=F(42, True), fill=WHITE)
        d.text((150, y + 72), s, font=F(28), fill=DIM)
        if i < 3:
            d.polygon([(W / 2 - 18, y + 128), (W / 2 + 18, y + 128), (W / 2, y + 152)], fill=couleur)
    legende(img, leg)
    fondu(img); emit(img, 4.3)


chaine("Kubernetes : du global au précis", K8S,
       [("1 · Cluster", "API, control plane, etcd"), ("2 · Nœud", "NotReady, pression mémoire, kubelet"),
        ("3 · Pod", "CrashLoop, OOMKilled, Pending, image"), ("4 · Réseau", "Service, DNS, NetworkPolicy, Ingress")],
       "On ne lit pas les logs du pod au hasard : on descend niveau par niveau.")
chaine("GitLab CI : où le pipeline s'arrête", GL,
       [("1 · Création", "aucun pipeline, rouge sans job"), ("2 · Runner", "pending, « This job is stuck »"),
        ("3 · Exécution", "failed, exit code, timeout"), ("4 · Effet", "vert, mais rien n'a changé")],
       "Chaque étape échoue à sa façon : chercher au mauvais endroit fait perdre des heures.")

# 7. démos réelles -------------------------------------------------------------------------------------------
img, d = nouvelle(); entete(d, "En vrai · cluster Kubernetes", K8S)
d.rounded_rectangle((40, 130, W - 40, 790), 14, fill=PANEL)
for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
    d.ellipse((62 + i * 24, 148, 78 + i * 24, 164), fill=c)
M, MB = F(25, mono=True), F(25, True, True)
lignes_k8s = [("> l'api renvoie des 500, les pods sont Running.", WHITE, MB),
              ("  trouve la cause, ne modifie rien sans moi", WHITE, MB), ("", FG, M),
              ("● kubectl logs …  → connexion base impossible", FG, M),
              ("● kubectl get networkpolicies -n commandes", FG, M),
              ("● nslookup depuis le pod → aucune réponse", FG, M), ("", FG, M),
              ("Cause : les NetworkPolicies bloquent le DNS.", GREEN, MB), ("", FG, M),
              ("Correctif proposé (à valider) :", ORANGE, MB),
              ("  ajouter une sortie DNS, sans toucher", ORANGE, M),
              ("  au default-deny-all. Je l'applique ?", ORANGE, M), ("", FG, M),
              ("> oui", WHITE, MB),
              ("● GET /api/orders 200  ✓", GREEN, MB)]
for i, (t, c, f) in enumerate(lignes_k8s):
    d.text((70, 190 + i * 38), t, font=f, fill=c)
legende(img, "Vraie panne sur un cluster : cause prouvée, correctif minimal, accord demandé avant d'agir.")
fondu(img); emit(img, 6.0)

img, d = nouvelle(); entete(d, "En vrai · gitlab.com", GL)
capture(img, f"{SRC_GL}/img/erreur.jpg", ((200, 76, 720, 210), (206, 230, 945, 275)), (40, 140, W - 40, 600))
d.text((60, 640), "Pipeline rouge, 0 job, aucun log.", font=F(38, True), fill=RED)
d.text((60, 695), "Diagnostic : stage non déclaré (prouvé par CI Lint).", font=F(32), fill=FG)
legende(img, "Projet réel : le skill trouve la cause là où il n'y a même pas de log à lire.")
fondu(img); emit(img, 4.5)

img, d = nouvelle(); entete(d, "En vrai · gitlab.com", GL)
capture(img, f"{SRC_GL}/img/graphe.jpg", ((200, 72, 640, 110), (215, 330, 830, 478), (830, 330, 1440, 478)), (40, 140, W - 40, 600))
d.text((60, 640), "Correctif poussé après accord → pipeline vert,", font=F(34, True), fill=GREEN)
d.text((60, 690), "8 jobs + pipeline enfant.", font=F(34, True), fill=GREEN)
legende(img, "Les 4 étapes de la chaîne GitLab testées en conditions réelles, sur des labs de cours.")
fondu(img); emit(img, 4.5)

# 8. garde-fous ----------------------------------------------------------------------------------------------
img, d = nouvelle(); entete(d, "Des garde-fous, pas juste des réponses", GREEN)
for i, (t, s) in enumerate([("Lecture seule par défaut", "kubectl get / glab api en GET"),
                            ("Toute modification est demandée", "impact + retour arrière annoncés"),
                            ("Jamais affaiblir pour faire passer", "ni probe supprimée, ni Protected décoché"),
                            ("Les secrets restent secrets", "jamais affichés ni recopiés")]):
    y = 160 + i * 150
    d.text((80, y + 4), "✓", font=F(60, True), fill=GREEN)
    d.text((160, y + 8), t, font=F(40, True), fill=WHITE)
    d.text((160, y + 62), s, font=F(30), fill=DIM)
legende(img, "Pensé pour la prod : un assistant qui aide sans prendre de risques à ta place.")
fondu(img); emit(img, 5.0)

# 9. mesuré --------------------------------------------------------------------------------------------------
img, d = nouvelle(); entete(d, "Mesuré, pas supposé", ORANGE)
lignes = [(CHIFFRES["gl_avec"], CHIFFRES["gl_sans"], "GitLab CI · 6 pannes difficiles, 3 essais chacune"),
          ("8/8", "3/8", "Kubernetes · incident réseau réel")]
d.text((360, 140), "avec le skill", font=F(30, True), fill=GREEN)
d.text((720, 140), "sans", font=F(30, True), fill=DIM)
for i, (a, s, t) in enumerate(lignes):
    y = 200 + i * 170
    d.rounded_rectangle((60, y, W - 60, y + 140), 16, fill=PANEL)
    d.text((90, y + 92), t, font=F(26), fill=DIM)
    d.text((360, y + 14), a, font=F(66, True), fill=GREEN)
    d.text((720, y + 14), s, font=F(66, True), fill=(150, 90, 90))
for i, (n, t) in enumerate([("135", "règles d'analyse statique GitLab CI"), ("28/28", "tests de non-régression"),
                            ("0", "fausse erreur sur 19 corrections de référence")]):
    y = 560 + i * 62
    d.text((80, y), n, font=F(40, True), fill=ORANGE)
    d.text((260, y + 6), t, font=F(32), fill=FG)
legende(img, "Chaque réponse notée à l'aveugle : avec et sans le skill, même modèle, mêmes questions.")
fondu(img); emit(img, 6.0)

# 10. compétences -------------------------------------------------------------------------------------------
img, d = nouvelle(); entete(d, "Ce que ce projet montre")
tags = [("Kubernetes", K8S), ("GitLab CI/CD", GL), ("Sécurité CI/CD", RED), ("Python", YELLOW),
        ("Diagnostic d'incident", BLUE), ("IA appliquée au DevOps", ORANGE), ("Tests & évaluation", GREEN),
        ("Documentation", DIM)]
x, y = 70, 170
for t, c in tags:
    w = d.textlength(t, font=F(38, True)) + 56
    if x + w > W - 70:
        x, y = 70, y + 108
    d.rounded_rectangle((x, y, x + w, y + 80), 40, fill=PANEL, outline=c, width=4)
    d.text((x + 28, y + 18), t, font=F(38, True), fill=WHITE)
    x += w + 22
legende(img, "Transformer de l'expertise DevOps en outils fiables, testés et documentés.")
fondu(img); emit(img, 4.8)

# 11. appel à l'action --------------------------------------------------------------------------------------
img, d = nouvelle()
centre(d, 200, "Open source", F(64, True), WHITE)
centre(d, 290, "méthode · scripts · tests · vidéos", F(34), DIM)
for i, (u, c) in enumerate([("github.com/taibi1995/gitlab-ci-debug-skill", GL),
                            ("github.com/taibi1995/kubernetes-devops-skills", K8S)]):
    y = 420 + i * 130
    d.rounded_rectangle((60, y, W - 60, y + 100), 18, fill=PANEL, outline=c, width=4)
    centre(d, y + 30, u, F(32, True, True), WHITE)
centre(d, 760, "Vos retours m'intéressent", F(40, True), ORANGE)
centre(d, 830, "Règles reformulées à partir des cours de Stéphane Robert", F(26), DIM)
fondu(img); emit(img, 5.5)

ff.stdin.close(); ff.wait()
print("vidéo :", OUT, round(temps[0], 1), "s")
