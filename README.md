# Band Hero Drum Controller - MIDI Mode

Application Python pour transformer la batterie **Band Hero** (PlayStation 3) en contrôleur MIDI. Les pads de la batterie déclenchent des sons audio de votre PC en temps réel.

## 🎯 Objectif

Cette application permet de :
- Détecter et se connecter à la batterie Band Hero via USB
- Mapper chaque pad à un son de batterie spécifique
- Jouer des samples audio en temps réel
- Utiliser vos propres sons de batterie (WAV, OGG, MP3)

## 🛠️ Installation

1. Assurez-vous que l'environnement virtuel est activé :
```powershell
.venv\Scripts\Activate.ps1
```

2. Installez les dépendances :
```powershell
pip install -r requirements.txt
```

## 🎵 Configuration des Sons

### Ajout de vos samples audio:

1. Placez vos fichiers audio dans le dossier `samples/`
2. Nommez-les selon ce format:
   - `kick.wav` - Grosse caisse (pédale)
   - `snare.wav` - Caisse claire (pad rouge)
   - `tom_high.wav` - Tom alto (pad jaune)
   - `tom_low.wav` - Tom basse (pad bleu)
   - `crash.wav` - Cymbale crash (pad vert)
   - `hihat.wav` - Hi-hat (cymbale jaune)

3. Formats supportés: `.wav`, `.ogg`, `.mp3`

**Note**: Si aucun sample n'est trouvé, l'application génère automatiquement des sons de remplacement pour tester.

### Sources de samples gratuits:
- [Freesound.org](https://freesound.org)
- [99Sounds](https://99sounds.org)
- LABS Drums (Spitfire Audio)

## 🚀 Utilisation

1. Connectez la batterie Band Hero à votre ordinateur via USB
2. Ajoutez vos samples audio dans le dossier `samples/`
3. Lancez l'application :
```powershell
python main.py
```

4. Frappez les pads de la batterie pour jouer des sons !
5. Appuyez sur `Ctrl+C` pour arrêter

## 🥁 Mapping des Pads

| Pad | Couleur/Type | Son par défaut |
|-----|--------------|----------------|
| Pad Rouge | Caisse claire | snare.wav |
| Pad Jaune | Tom alto | tom_high.wav |
| Pad Bleu | Tom basse | tom_low.wav |
| Pad Vert | Crash cymbal | crash.wav |
| Pédale | Grosse caisse | kick.wav |
| Cymbale jaune | Hi-hat | hihat.wav |

## 📋 Prérequis

- Python 3.12+
- pygame 2.5.0+
- numpy 1.24.0+
- Batterie Band Hero pour PlayStation 3
- Connexion USB
- (Optionnel) Fichiers audio pour les sons de batterie

## 🔧 Fonctionnalités

- ✅ Détection automatique du contrôleur
- ✅ Chargement automatique des samples audio
- ✅ Génération de sons de remplacement si aucun sample
- ✅ Support multi-canaux (plusieurs sons simultanés)
- ✅ Faible latence audio (buffer optimisé)
- ✅ Support WAV, OGG, MP3
- ✅ Affichage en temps réel des pads frappés

## 🎮 Mode d'Emploi

L'application fonctionne comme une vraie batterie électronique:
- Chaque frappe sur un pad joue instantanément le son correspondant
- Plusieurs pads peuvent sonner en même temps
- La console affiche les pads frappés en temps réel

## 🔧 Personnalisation

### Changer le dossier des samples:
```python
controller = BandHeroDrumController(samples_dir="mon_dossier")
```

### Modifier le mapping des boutons:
Éditez le dictionnaire `drum_mapping` dans la classe `BandHeroDrumController`

## 🐛 Dépannage

**Aucun contrôleur détecté:**
- Vérifiez que la batterie est bien connectée en USB
- Essayez un autre port USB
- Redémarrez l'application

**Pas de son:**
- Vérifiez que des fichiers audio sont présents dans `samples/`
- Vérifiez le volume de votre PC
- L'application génère des beeps si aucun sample n'est trouvé

**Latence:**
- Utilisez des fichiers WAV plutôt que MP3
- Réduisez la taille des fichiers audio
- Le buffer est déjà optimisé à 512 échantillons

## 📝 Architecture Technique

- **pygame.joystick**: Gestion du contrôleur USB
- **pygame.mixer**: Lecture audio multi-canaux
- **numpy**: Génération de sons synthétiques
- Buffer audio: 512 échantillons pour faible latence
- Fréquence d'échantillonnage: 44100 Hz
- Taux de rafraîchissement: 120 FPS

